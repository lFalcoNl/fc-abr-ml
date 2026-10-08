# v4 development run v4_d15

Sessions: 879 (easy 37, medium 507, hard 335), 24 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 10.924 | 3.089 | -0.539 | 2.036 |
| bola | 10.020 | 3.807 | 0.637 | 2.860 |
| dashjs_dynamic | 9.539 | 2.490 | -0.738 | 1.557 |
| bba0 | 11.503 | -4.783 | -8.451 | -5.496 |
| hlsjs | 9.815 | 0.822 | -2.804 | -0.182 |
| festive | 0.238 | -0.570 | -1.759 | -0.989 |
| robustmpc | 10.519 | 3.930 | 0.457 | 2.884 |
| pensieve_v12 | 10.466 | 2.989 | -0.305 | 2.048 |
| pensieve_ctrl13 | 10.612 | 2.980 | -0.419 | 2.006 |
| c_rb8 | 12.084 | 4.774 | 1.208 | 3.722 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| b_rb8 | 12.074 | 4.764 | 1.224 | 3.723 |
| c_ff15 | 12.041 | 4.766 | **1.230** | 3.725 |
| c_ff2 | 11.966 | 4.758 | 1.228 | 3.716 |
| c_sf25 | 12.084 | 4.765 | 1.219 | 3.721 |
| c_s1 | 12.092 | 4.735 | 1.173 | 3.687 |
| c_rb0 | 12.082 | 4.794 | 1.217 | 3.738 |
| cx_rb8 | 12.035 | 4.730 | 1.194 | 3.690 |
| c_ff15_s1 | 12.049 | 4.725 | 1.208 | 3.693 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=6) | belgium_4g:bus (easy, n=5) | belgium_4g:tram (medium, n=6) | ireland_5g:static (medium, n=41) | norway_3g:bus (medium, n=11) | norway_3g:train (hard, n=19) | ireland_5g:driving (hard, n=37) | norway_3g:ferry (hard, n=21) | norway_3g:metro (hard, n=14) | norway_3g:car (hard, n=3) | belgium_4g:bicycle (medium, n=4) | belgium_4g:foot (medium, n=9) | belgium_4g:train (medium, n=6) | norway_3g:tram (medium, n=107) | ireland_4g:static_B (easy, n=8) | ireland_4g:pedestrian_B (easy, n=18) | ireland_4g:bus_B (medium, n=12) | ireland_4g:car_B (medium, n=75) | ireland_4g:car_A (medium, n=236) | ireland_4g:bus_A (hard, n=17) | ireland_4g:static_A (hard, n=50) | ireland_4g:train_B (hard, n=18) | ireland_4g:pedestrian_A (hard, n=114) | ireland_4g:train_A (hard, n=42) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 13.386 | 13.728 | 10.777 | 11.180 | -1.529 | -3.001 | 5.134 | -4.054 | -7.366 | -1.441 | 10.464 | 11.909 | 7.293 | -2.127 | 14.307 | 7.821 | 5.870 | 7.943 | 1.816 | 0.762 | 0.612 | -1.314 | 1.643 | -7.810 |
| bola | 12.156 | 12.722 | 9.547 | 9.722 | 0.071 | -1.670 | 4.630 | -2.418 | -5.991 | 0.588 | 10.224 | 11.171 | 5.642 | -1.015 | 13.407 | 7.052 | 5.475 | 7.254 | 3.378 | 2.701 | 1.853 | 0.091 | 2.551 | -5.340 |
| dashjs_dynamic | 12.150 | 12.892 | 9.301 | 9.363 | -1.536 | -2.873 | 4.175 | -4.054 | -7.367 | -1.441 | 9.649 | 10.883 | 4.493 | -2.127 | 12.922 | 6.234 | 4.535 | 6.571 | 1.511 | 0.909 | 0.546 | -0.866 | 1.242 | -7.697 |
| bba0 | 13.240 | 13.966 | 10.857 | 10.774 | -11.291 | -25.385 | 5.205 | -21.737 | -34.421 | -10.438 | 11.309 | 12.498 | 7.680 | -33.252 | 13.843 | 9.200 | 5.264 | 7.433 | -0.315 | -1.719 | -4.324 | -5.840 | -4.461 | -16.964 |
| hlsjs | 12.701 | 13.084 | 7.254 | 9.827 | -2.308 | -4.075 | 0.954 | -5.837 | -7.731 | -0.277 | 8.370 | 9.971 | 5.555 | -2.896 | 12.755 | 6.638 | -0.501 | 4.444 | -0.756 | 0.590 | -0.081 | -2.472 | -1.076 | -12.009 |
| festive | 0.112 | 0.184 | 0.232 | -0.746 | 0.045 | -2.279 | 0.845 | -2.512 | -6.392 | 0.525 | 0.319 | 0.220 | 0.097 | -1.278 | 0.148 | 0.335 | 0.686 | 0.079 | -0.599 | 0.593 | 0.661 | -1.177 | -1.073 | -8.002 |
| robustmpc | 12.940 | 12.847 | 9.622 | 10.525 | -0.346 | -1.716 | 4.552 | -2.654 | -6.470 | 0.579 | 10.140 | 11.391 | 5.906 | -1.181 | 13.745 | 7.632 | 6.030 | 7.594 | 3.445 | 1.888 | 1.573 | 0.596 | 2.646 | -6.221 |
| pensieve_v12 | 14.041 | 13.962 | 10.710 | 10.907 | 0.213 | -1.244 | 3.654 | -2.003 | -5.879 | 0.187 | 10.976 | 11.490 | 8.723 | -0.961 | 14.250 | 6.621 | 5.526 | 7.019 | 1.322 | 0.505 | 0.977 | -1.729 | 2.030 | -8.279 |
| pensieve_ctrl13 | 14.100 | 13.941 | 9.908 | 10.042 | 0.274 | -1.455 | 3.708 | -2.232 | -5.967 | 0.324 | 11.464 | 10.943 | 8.808 | -0.926 | 14.268 | 6.900 | 4.470 | 7.046 | 1.510 | 0.474 | 1.266 | -0.498 | 1.687 | -8.931 |
| c_rb8 | 14.427 | 14.214 | 11.595 | 11.912 | 0.326 | -1.504 | 6.086 | -1.940 | -5.850 | 0.632 | 11.691 | 12.842 | 7.438 | -0.913 | 14.761 | 9.522 | 7.040 | 8.974 | 4.203 | 2.874 | 2.042 | -0.227 | 3.417 | -4.942 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| b_rb8 | 14.427 | 14.190 | 11.582 | 11.869 | 0.346 | -1.502 | 6.075 | -1.933 | -5.850 | 0.637 | 11.661 | 12.805 | 7.329 | -0.912 | 14.761 | 9.508 | 7.034 | 8.937 | 4.205 | 2.840 | 2.041 | 0.165 | 3.413 | -4.949 |
| c_ff15 | 14.427 | 14.214 | 11.714 | 11.867 | 0.326 | -1.504 | 6.072 | -1.940 | -5.850 | 0.632 | 11.559 | 12.769 | 7.138 | -0.913 | 14.639 | 9.488 | 7.014 | 8.924 | 4.222 | 2.820 | 2.042 | 0.321 | 3.404 | -4.934 |
| c_ff2 | 14.304 | 14.190 | 11.465 | 11.964 | 0.326 | -1.504 | 5.994 | -1.940 | -5.850 | 0.632 | 11.508 | 12.669 | 6.715 | -0.913 | 14.578 | 9.407 | 6.962 | 8.895 | 4.220 | 2.793 | 2.042 | 0.389 | 3.383 | -4.846 |
| c_sf25 | 14.427 | 14.214 | 11.595 | 11.929 | 0.537 | -1.488 | 6.112 | -1.902 | -5.850 | 0.676 | 11.691 | 12.842 | 7.438 | -0.911 | 14.761 | 9.522 | 7.053 | 8.992 | 4.164 | 2.908 | 2.073 | -0.209 | 3.422 | -4.979 |
| c_s1 | 14.427 | 14.214 | 11.671 | 11.933 | 0.326 | -1.496 | 6.170 | -1.940 | -5.850 | 0.632 | 11.744 | 12.845 | 7.438 | -0.913 | 14.761 | 9.537 | 7.074 | 9.040 | 4.090 | 2.892 | 2.046 | -0.356 | 3.306 | -4.957 |
| c_rb0 | 14.427 | 14.214 | 11.613 | 11.940 | 0.326 | -1.504 | 6.015 | -1.940 | -5.850 | 0.632 | 11.710 | 12.847 | 7.469 | -0.913 | 14.761 | 9.518 | 7.049 | 9.028 | 4.222 | 2.899 | 2.042 | -0.131 | 3.429 | -4.894 |
| cx_rb8 | 14.406 | 14.214 | 11.833 | 11.989 | 0.326 | -1.496 | 6.082 | -1.940 | -5.850 | 0.632 | 11.612 | 12.732 | 6.887 | -0.913 | 14.639 | 9.483 | 6.980 | 8.986 | 4.108 | 2.916 | 2.046 | 0.471 | 3.285 | -5.020 |
| c_ff15_s1 | 14.427 | 14.214 | 11.846 | 11.888 | 0.326 | -1.496 | 6.150 | -1.940 | -5.850 | 0.632 | 11.612 | 12.773 | 7.138 | -0.913 | 14.639 | 9.503 | 7.048 | 8.977 | 4.107 | 2.873 | 2.046 | 0.471 | 3.294 | -4.970 |

c_rb8: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
b_rb8: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
c_ff15: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
c_ff2: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
c_sf25: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
c_s1: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
c_rb0: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
cx_rb8: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
c_ff15_s1: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)

## c_rb8 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.686 | [+1.527, +1.858] | 752/879 | 1.2e-72 | 8.1e-111 | BETTER |
| pooled | bola | +0.862 | [+0.738, +0.987] | 646/879 | 5e-38 | 5.3e-62 | BETTER |
| pooled | dashjs_dynamic | +2.166 | [+2.021, +2.319] | 819/879 | 1.1e-124 | 1.3e-128 | BETTER |
| pooled | bba0 | +9.218 | [+8.322, +10.144] | 730/879 | 8.2e-72 | 5.7e-100 | BETTER |
| pooled | hlsjs | +3.904 | [+3.387, +4.453] | 718/879 | 1.3e-41 | 1.9e-94 | BETTER |
| pooled | festive | +4.711 | [+4.339, +5.072] | 766/879 | 3.2e-105 | 9.1e-112 | BETTER |
| pooled | robustmpc | +0.839 | [+0.709, +0.962] | 731/879 | 7.6e-35 | 3.7e-81 | BETTER |
| pooled | pensieve_v12 | +1.674 | [+1.401, +1.969] | 683/879 | 1.6e-28 | 2.2e-56 | BETTER |
| pooled | pensieve_ctrl13 | +1.716 | [+1.423, +2.023] | 691/879 | 1.8e-27 | 1.3e-55 | BETTER |
| easy | dashjs_throughput | +1.160 | [+0.870, +1.450] | 32/37 | 2.8e-09 | 7.8e-09 | BETTER |
| easy | bola | +2.064 | [+1.653, +2.509] | 37/37 | 3.5e-11 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.545 | [+2.071, +3.023] | 36/37 | 2e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.581 | [+0.242, +0.932] | 29/37 | 0.0026 | 0.0025 | BETTER |
| easy | hlsjs | +2.269 | [+1.429, +3.185] | 27/37 | 1.9e-05 | 3.7e-05 | BETTER |
| easy | festive | +11.846 | [+10.793, +12.844] | 37/37 | 3.1e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.565 | [+1.250, +1.885] | 36/37 | 1.9e-11 | 9e-11 | BETTER |
| easy | pensieve_v12 | +1.618 | [+0.760, +2.617] | 32/37 | 0.0021 | 4.1e-05 | BETTER |
| easy | pensieve_ctrl13 | +1.472 | [+0.635, +2.416] | 31/37 | 0.0029 | 0.00046 | BETTER |
| medium | dashjs_throughput | +1.685 | [+1.478, +1.919] | 433/507 | 3.2e-41 | 8.4e-63 | BETTER |
| medium | bola | +0.967 | [+0.824, +1.105] | 383/507 | 4.3e-34 | 7.4e-41 | BETTER |
| medium | dashjs_dynamic | +2.284 | [+2.102, +2.473] | 478/507 | 1.3e-84 | 4.2e-76 | BETTER |
| medium | bba0 | +9.557 | [+8.358, +10.805] | 417/507 | 4.2e-43 | 2.9e-57 | BETTER |
| medium | hlsjs | +3.952 | [+3.325, +4.626] | 404/507 | 1.4e-28 | 5.3e-52 | BETTER |
| medium | festive | +5.343 | [+4.861, +5.830] | 441/507 | 7.4e-74 | 1.5e-66 | BETTER |
| medium | robustmpc | +0.844 | [+0.692, +0.983] | 422/507 | 1.1e-26 | 8.5e-47 | BETTER |
| medium | pensieve_v12 | +1.785 | [+1.392, +2.213] | 373/507 | 1.8e-16 | 5.6e-27 | BETTER |
| medium | pensieve_ctrl13 | +1.794 | [+1.386, +2.229] | 374/507 | 7.8e-16 | 1.2e-24 | BETTER |
| hard | dashjs_throughput | +1.747 | [+1.481, +2.030] | 287/335 | 1.8e-29 | 9.5e-45 | BETTER |
| hard | bola | +0.571 | [+0.344, +0.802] | 226/335 | 2.3e-06 | 7.4e-16 | BETTER |
| hard | dashjs_dynamic | +1.946 | [+1.682, +2.217] | 305/335 | 5.1e-36 | 1.1e-48 | BETTER |
| hard | bba0 | +9.659 | [+8.210, +11.167] | 284/335 | 3e-30 | 8.1e-43 | BETTER |
| hard | hlsjs | +4.012 | [+3.086, +5.095] | 287/335 | 3.2e-14 | 4.4e-41 | BETTER |
| hard | festive | +2.967 | [+2.456, +3.482] | 288/335 | 1.3e-24 | 1.6e-40 | BETTER |
| hard | robustmpc | +0.751 | [+0.505, +0.989] | 273/335 | 6.7e-09 | 2.5e-30 | BETTER |
| hard | pensieve_v12 | +1.513 | [+1.117, +1.934] | 278/335 | 2.9e-12 | 3.7e-28 | BETTER |
| hard | pensieve_ctrl13 | +1.627 | [+1.183, +2.083] | 286/335 | 6.6e-12 | 6.1e-31 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 2.036 | 0.871 | -4.568 | -15.004 |
| bola | 2.860 | 2.437 | -1.864 | -10.959 |
| dashjs_dynamic | 1.557 | 0.942 | -4.388 | -14.306 |
| bba0 | -5.496 | 1.078 | -33.452 | -48.067 |
| hlsjs | -0.182 | 0.139 | -11.335 | -24.389 |
| festive | -0.989 | 0.152 | -3.074 | -12.244 |
| robustmpc | 2.884 | 1.599 | -2.074 | -10.379 |
| pensieve_v12 | 2.048 | 0.509 | -4.393 | -15.557 |
| pensieve_ctrl13 | 2.006 | 0.672 | -5.058 | -16.088 |
| c_rb8 | 3.722 | 2.480 | -1.692 | -10.688 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| b_rb8 | 3.723 | 2.475 | -1.687 | -10.604 |
| c_ff15 | 3.725 | 2.480 | -1.687 | -10.600 |
| c_ff2 | 3.716 | 2.527 | -1.687 | -10.559 |
| c_sf25 | 3.721 | 2.513 | -1.716 | -10.741 |
| c_s1 | 3.687 | 2.527 | -1.716 | -11.275 |
| c_rb0 | 3.738 | 2.529 | -1.692 | -10.658 |
| cx_rb8 | 3.690 | 2.487 | -1.692 | -11.085 |
| c_ff15_s1 | 3.693 | 2.527 | -1.692 | -11.138 |

c_rb8 CVaR10 minus each competitor's: dashjs_throughput +4.316, bola +0.271, dashjs_dynamic +3.618, bba0 +37.379, hlsjs +13.701, festive +1.556, robustmpc -0.309, pensieve_v12 +4.869, pensieve_ctrl13 +5.400

## Every benchmark metric, pooled (mean per session; last columns: c_rb8 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | c_rb8 | E | b_rb8 | c_ff15 | c_ff2 | c_sf25 | c_s1 | c_rb0 | cx_rb8 | c_ff15_s1 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.722 | 3.785 | 3.723 | 3.725 | 3.716 | 3.721 | 3.687 | 3.738 | 3.690 | 3.693 | +0.839 | 1.6e-81 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.076 | 5.497 | 5.065 | 5.055 | 5.029 | 5.085 | 5.090 | 5.094 | 5.055 | 5.069 | +0.787 | 1.3e-100 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.210 | -1.189 | -0.178 | -0.139 | -0.102 | -0.240 | -0.389 | -0.204 | -0.278 | -0.305 | +0.989 | 9.6e-58 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.049 | 2.073 | 2.051 | 2.054 | 2.056 | 2.053 | 2.046 | 2.068 | 2.052 | 2.051 | +0.100 | 7.8e-39 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.530 | 8.862 | 8.536 | 8.537 | 8.541 | 8.572 | 8.544 | 8.565 | 8.549 | 8.552 | +0.767 | 1.7e-81 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.901 | 2.916 | 2.900 | 2.904 | 2.905 | 2.907 | 2.906 | 2.904 | 2.907 | 2.908 | +0.127 | 1.8e-66 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.156 | 6.741 | 6.144 | 6.131 | 6.107 | 6.174 | 6.180 | 6.172 | 6.137 | 6.155 | +0.989 | 2.7e-133 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.575 | 0.641 | 0.575 | 0.573 | 0.572 | 0.580 | 0.577 | 0.576 | 0.575 | 0.576 | +0.098 | 2.7e-133 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 55.4% | 58.6% | 55.5% | 55.4% | 55.4% | 56.2% | 55.6% | 55.5% | 55.6% | 55.6% | +0.052 | 6.5e-47 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.998 | 5.499 | 3.952 | 3.899 | 3.832 | 4.039 | 4.205 | 4.011 | 4.048 | 4.093 | +0.462 | 0.0037 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.633 | 0.999 | 0.636 | 0.622 | 0.612 | 0.645 | 0.636 | 0.641 | 0.628 | 0.627 | +0.033 | 0.14 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 31.3% | 46.8% | 31.4% | 30.5% | 29.7% | 31.5% | 31.3% | 31.3% | 30.1% | 30.5% | +0.025 | 0.087 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.015 | 0.021 | 0.015 | 0.014 | 0.014 | 0.015 | 0.015 | 0.015 | 0.015 | 0.015 | +0.002 | 0.0037 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 6.9e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.669 | 10.453 | 10.706 | 10.734 | 10.808 | 10.709 | 10.515 | 10.634 | 10.611 | 10.584 | +3.495 | 1.6e-78 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.583 | 0.615 | 0.586 | 0.588 | 0.595 | 0.588 | 0.575 | 0.580 | 0.580 | 0.580 | +0.221 | 8.6e-98 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.156 | 6.741 | 6.144 | 6.131 | 6.107 | 6.174 | 6.180 | 6.172 | 6.137 | 6.155 | +0.989 | 2.7e-133 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.851 | 2.341 | 1.836 | 1.818 | 1.796 | 1.864 | 1.918 | 1.855 | 1.867 | 1.882 | -0.071 | 1e-27 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.583 | 0.615 | 0.586 | 0.588 | 0.595 | 0.588 | 0.575 | 0.580 | 0.580 | 0.580 | +0.221 | 8.6e-98 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.158 | 3.251 | 3.157 | 3.158 | 3.155 | 3.166 | 3.165 | 3.164 | 3.162 | 3.164 | +0.155 | 5.6e-78 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.340 | 4.197 | 4.339 | 4.345 | 4.350 | 4.336 | 4.337 | 4.337 | 4.344 | 4.343 | -0.011 | 3e-12 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.193 | 0.305 | 0.194 | 0.190 | 0.187 | 0.197 | 0.194 | 0.196 | 0.192 | 0.192 | +0.010 | 0.098 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.558 | 4.324 | 3.533 | 3.493 | 3.433 | 3.562 | 3.653 | 3.568 | 3.537 | 3.590 | -0.172 | 5.2e-34 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.124 | 3.533 | 3.084 | 3.076 | 3.016 | 3.128 | 3.135 | 3.184 | 3.049 | 3.085 | +0.821 | 4.1e-15 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.7% | 13.0% | 13.7% | 13.6% | 13.6% | 13.7% | 13.6% | 13.0% | 13.6% | 13.6% | +0.018 | 9.6e-25 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.784 | 1.849 | 1.757 | 1.762 | 1.734 | 1.787 | 1.791 | 1.742 | 1.745 | 1.770 | +0.392 | 3.8e-80 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.948 | 3.785 | 3.962 | 3.966 | 3.975 | 3.967 | 3.818 | 3.933 | 3.829 | 3.843 | +2.786 | 1.7e-98 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 150.983 | 165.317 | 150.684 | 150.358 | 149.769 | 151.415 | 151.569 | 151.368 | 150.508 | 150.941 | +24.257 | 2.8e-133 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.351 | 10.756 | 11.353 | 11.365 | 11.377 | 11.316 | 11.336 | 11.334 | 11.355 | 11.350 | -0.418 | 1.6e-101 | worse |
| decision time ms | 0.020 | 0.025 | 0.027 | 0.019 | 0.021 | 0.025 | 2.122 | 0.550 | 0.546 | 24.113 | 24.560 | 24.063 | 24.039 | 24.070 | 24.035 | 24.037 | 24.577 | 24.051 | 24.076 | +21.992 | 5.6e-144 | worse |

## Per part: mean QoE / share of sessions with a stall / rebuffer s

| controller | v1_val (n=73) | external (n=126) | v1_test (n=90) | irish4g (n=590) |
|---|---|---|---|---|
| dashjs_throughput | 3.428 / 0.329 / 4.55 | -0.276 / 0.357 / 2.26 | 3.836 / 0.300 / 7.13 | 2.083 / 0.451 / 7.32 |
| bola | 3.415 / 0.356 / 3.48 | 0.529 / 0.310 / 1.68 | 3.896 / 0.244 / 5.48 | 3.132 / 0.269 / 3.89 |
| dashjs_dynamic | 2.583 / 0.329 / 4.19 | -0.508 / 0.341 / 2.16 | 3.099 / 0.244 / 6.50 | 1.635 / 0.325 / 5.80 |
| bba0 | -5.585 / 0.603 / 31.93 | -26.620 / 0.881 / 82.60 | -3.553 / 0.533 / 29.75 | -1.269 / 0.634 / 19.97 |
| hlsjs | 0.706 / 0.329 / 10.98 | -1.217 / 0.421 / 6.55 | 2.637 / 0.333 / 10.23 | -0.500 / 0.392 / 15.10 |
| festive | -0.792 / 0.288 / 3.62 | -1.055 / 0.310 / 1.98 | -1.356 / 0.256 / 5.33 | -0.943 / 0.195 / 3.99 |
| robustmpc | 3.517 / 0.329 / 3.06 | 0.414 / 0.317 / 1.49 | 4.020 / 0.244 / 4.97 | 3.159 / 0.283 / 3.81 |
| pensieve_v12 | 3.905 / 0.260 / 5.01 | 0.768 / 0.190 / 1.93 | 4.117 / 0.289 / 7.72 | 1.776 / 0.392 / 9.95 |
| pensieve_ctrl13 | 3.786 / 0.315 / 5.53 | 0.779 / 0.198 / 2.08 | 3.691 / 0.333 / 8.08 | 1.791 / 0.449 / 11.16 |
| E | 5.072 / 0.370 / 3.54 | 0.924 / 0.278 / 1.68 | 5.331 / 0.344 / 5.45 | 4.001 / 0.539 / 6.56 |
| b_rb8 | 4.653 / 0.288 / 3.41 | 0.860 / 0.278 / 1.50 | 5.038 / 0.300 / 5.31 | 4.018 / 0.327 / 4.33 |
| c_rb8 | 4.657 / 0.288 / 3.42 | 0.868 / 0.278 / 1.50 | 5.056 / 0.300 / 5.31 | 4.013 / 0.325 / 4.40 |
| c_ff15 | 4.637 / 0.288 / 3.42 | 0.844 / 0.278 / 1.50 | 5.055 / 0.278 / 5.23 | 4.024 / 0.317 / 4.27 |
| c_ff2 | 4.566 / 0.288 / 3.41 | 0.815 / 0.278 / 1.50 | 5.098 / 0.267 / 4.94 | 4.019 / 0.307 / 4.21 |
| c_sf25 | 4.706 / 0.274 / 3.34 | 0.869 / 0.278 / 1.50 | 5.075 / 0.300 / 5.33 | 4.002 / 0.331 / 4.47 |
| c_s1 | 4.690 / 0.288 / 3.42 | 0.870 / 0.278 / 1.50 | 5.081 / 0.300 / 5.31 | 3.952 / 0.325 / 4.71 |
| c_rb0 | 4.662 / 0.288 / 3.42 | 0.870 / 0.278 / 1.50 | 5.037 / 0.300 / 5.41 | 4.037 / 0.325 / 4.41 |
| cx_rb8 | 4.657 / 0.288 / 3.42 | 0.831 / 0.278 / 1.50 | 5.106 / 0.278 / 4.95 | 3.964 / 0.312 / 4.53 |
| c_ff15_s1 | 4.670 / 0.288 / 3.42 | 0.846 / 0.278 / 1.50 | 5.080 / 0.278 / 5.23 | 3.969 / 0.317 / 4.55 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| b_rb8 | 3.723 | 12.074 | 4.764 | 1.224 | 21/24 | 4 | 27 | 4 |
| c_rb8 | 3.722 | 12.084 | 4.774 | 1.208 | 21/24 | 4 | 27 | 4 |
| c_ff15 | 3.725 | 12.041 | 4.766 | 1.230 | 21/24 | 4 | 26 | 5 |
| c_ff2 | 3.716 | 11.966 | 4.758 | 1.228 | 21/24 | 4 | 25 | 6 |
| c_sf25 | 3.721 | 12.084 | 4.765 | 1.219 | 21/24 | 4 | 28 | 3 |
| c_s1 | 3.687 | 12.092 | 4.735 | 1.173 | 21/24 | 4 | 26 | 5 |
| c_rb0 | 3.738 | 12.082 | 4.794 | 1.217 | 21/24 | 4 | 27 | 4 |
| cx_rb8 | 3.690 | 12.035 | 4.730 | 1.194 | 21/24 | 4 | 25 | 6 |
| c_ff15_s1 | 3.693 | 12.049 | 4.725 | 1.208 | 21/24 | 4 | 27 | 4 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | b_rb8 | c_rb8 | c_ff15 | c_ff2 | c_sf25 | c_s1 | c_rb0 | cx_rb8 | c_ff15_s1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 3.952 | 3.998 | 3.899 | 3.832 | 4.039 | 4.205 | 4.011 | 4.048 | 4.093 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.636 | 0.633 | 0.622 | 0.612 | 0.645 | 0.636 | 0.641 | 0.628 | 0.627 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.314 | 0.313 | 0.305 | 0.297 | 0.315 | 0.313 | 0.313 | 0.301 | 0.305 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.533 | 3.558 | 3.493 | 3.433 | 3.562 | 3.653 | 3.568 | 3.537 | 3.590 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.706 | 10.669 | 10.734 | 10.808 | 10.709 | 10.515 | 10.634 | 10.611 | 10.584 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.586 | 0.583 | 0.588 | 0.595 | 0.588 | 0.575 | 0.580 | 0.580 | 0.580 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.962 | 3.948 | 3.966 | 3.975 | 3.967 | 3.818 | 3.933 | 3.829 | 3.843 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.144 | 6.156 | 6.131 | 6.107 | 6.174 | 6.180 | 6.172 | 6.137 | 6.155 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.900 | 2.901 | 2.904 | 2.905 | 2.907 | 2.906 | 2.904 | 2.907 | 2.908 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.178 | -0.210 | -0.139 | -0.102 | -0.240 | -0.389 | -0.204 | -0.278 | -0.305 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.051 | 2.049 | 2.054 | 2.056 | 2.053 | 2.046 | 2.068 | 2.052 | 2.051 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.137 | 3.139 | 3.137 | 3.121 | 3.133 | 3.112 | 3.158 | 3.109 | 3.113 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 1.966 | 1.973 | 1.962 | 1.931 | 1.956 | 1.962 | 1.999 | 1.949 | 1.953 |

### all / E: failed checks

* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 8.762 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.795 (p 5.2e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.279 (p 7.2e-05)
* secondary, significantly worse: rebuffer s vs festive: +1.691 (p 5.2e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.962 (p 1.3e-31)
* secondary, significantly worse: stall events vs bola: +0.333 (p 1.1e-23)
* secondary, significantly worse: stall events vs festive: +0.259 (p 1.2e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.399 (p 2.5e-30)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00016)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 3.1e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.3e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.3e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 1e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 7.5e-24)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.126 (p 1.1e-13)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.077 (p 1.6e-06)
* secondary, significantly worse: longest stall s vs bola: +1.219 (p 7.2e-27)
* secondary, significantly worse: longest stall s vs festive: +1.387 (p 4e-20)
* secondary, significantly worse: longest stall s vs robustmpc: +0.593 (p 0.00062)
* secondary, significantly worse: switches vs dashjs_throughput: +3.587 (p 9.2e-90)
* secondary, significantly worse: switches vs hlsjs: +8.203 (p 1.3e-129)
* secondary, significantly worse: switches vs festive: +7.027 (p 2.7e-137)
* secondary, significantly worse: switches vs robustmpc: +3.279 (p 9.1e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.922 (p 1e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.663 (p 1.1e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.242 (p 1.1e-100)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.477 (p 3.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.565 (p 3.8e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.253 (p 6.1e-92)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.235 (p 1.2e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.220 (p 2.5e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.224 (p 7.6e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.673 (p 2e-120)
* secondary, significantly worse: oscillations vs festive: +3.585 (p 2.7e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.623 (p 2.3e-95)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.510 (p 3.3e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.258 (p 4.4e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.020 (p 0.0078)
* secondary, significantly worse: QoE mu 50 vs bola: -0.321 (p 8.7e-12)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.164 (p 0.11)

### all / b_rb8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 7.329 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.165 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.249 (p 0.013)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.416 (p 0.0022)
* secondary, significantly worse: sessions with a stall vs bola: +0.034 (p 0.0071)
* secondary, significantly worse: sessions with a stall vs festive: +0.089 (p 5.4e-09)
* secondary, significantly worse: longest stall s vs bola: +0.428 (p 8.3e-06)
* secondary, significantly worse: longest stall s vs festive: +0.597 (p 0.00013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.841 (p 4.2e-107)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.418 (p 0.0098)
* secondary, significantly worse: switches vs hlsjs: +8.456 (p 9.2e-133)
* secondary, significantly worse: switches vs festive: +7.281 (p 6e-139)
* secondary, significantly worse: switches vs robustmpc: +3.532 (p 8.5e-80)
* secondary, significantly worse: switches vs pensieve_v12: +2.175 (p 1.8e-41)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.917 (p 6e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.212 (p 4.3e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.448 (p 8.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.536 (p 5.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.223 (p 7.6e-99)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.205 (p 1.6e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.191 (p 2.4e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.402 (p 3.1e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.851 (p 1.5e-123)
* secondary, significantly worse: oscillations vs festive: +3.762 (p 2.3e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.801 (p 3.2e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.687 (p 1.5e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.436 (p 4.7e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.157 (p 1.4e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.617 (p 1.2e-45)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.145 (p 0.098)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.036 (p 0.13)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.026 (p 0.074)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.010 (p 0.16)

### all / c_rb8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.295 (p 0.014)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.462 (p 0.0038)
* secondary, significantly worse: sessions with a stall vs bola: +0.033 (p 0.009)
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 9.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.453 (p 1.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.622 (p 0.00013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.803 (p 1.8e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.380 (p 0.016)
* secondary, significantly worse: switches vs hlsjs: +8.419 (p 1.3e-132)
* secondary, significantly worse: switches vs festive: +7.243 (p 1.9e-138)
* secondary, significantly worse: switches vs robustmpc: +3.495 (p 2.1e-78)
* secondary, significantly worse: switches vs pensieve_v12: +2.138 (p 5.2e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.879 (p 1.5e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.210 (p 2.9e-105)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.445 (p 3.2e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.534 (p 7.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 1e-97)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.203 (p 3.8e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.188 (p 1.1e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.387 (p 2.1e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.836 (p 3.1e-123)
* secondary, significantly worse: oscillations vs festive: +3.747 (p 4.9e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.786 (p 1.8e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.672 (p 8.5e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.421 (p 1.7e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.145 (p 3.8e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.605 (p 2.1e-43)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.191 (p 0.11)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.033 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.025 (p 0.086)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.16)

### all / c_ff15: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.138 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.321 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.363 (p 0.012)
* secondary, significantly worse: sessions with a stall vs bola: +0.025 (p 0.044)
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.388 (p 8.5e-05)
* secondary, significantly worse: longest stall s vs festive: +0.557 (p 0.00066)
* secondary, significantly worse: switches vs dashjs_throughput: +3.868 (p 2.2e-108)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.445 (p 0.0064)
* secondary, significantly worse: switches vs hlsjs: +8.484 (p 1.4e-133)
* secondary, significantly worse: switches vs festive: +7.308 (p 1.1e-138)
* secondary, significantly worse: switches vs robustmpc: +3.560 (p 4.7e-81)
* secondary, significantly worse: switches vs pensieve_v12: +2.203 (p 4.2e-42)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.944 (p 2.3e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.214 (p 1.3e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.450 (p 1.8e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.538 (p 7.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.226 (p 7.7e-101)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.207 (p 3.3e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.193 (p 2.6e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.405 (p 3.9e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.854 (p 3.3e-124)
* secondary, significantly worse: oscillations vs festive: +3.766 (p 5.3e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.804 (p 1.6e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.691 (p 2e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.439 (p 6.3e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.170 (p 1.8e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.630 (p 7.3e-48)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.196 (p 0.051)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.092 (p 0.23)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.023 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.24)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.27)

### all / c_ff2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.082
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 6.715 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.389 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.295 (p 0.039)
* secondary, significantly worse: sessions with a stall vs festive: +0.072 (p 1e-06)
* secondary, significantly worse: longest stall s vs bola: +0.328 (p 0.00088)
* secondary, significantly worse: longest stall s vs festive: +0.496 (p 0.0021)
* secondary, significantly worse: switches vs dashjs_throughput: +3.942 (p 4.9e-111)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.519 (p 0.0022)
* secondary, significantly worse: switches vs hlsjs: +8.557 (p 1.8e-134)
* secondary, significantly worse: switches vs festive: +7.382 (p 3.5e-139)
* secondary, significantly worse: switches vs robustmpc: +3.634 (p 3.5e-85)
* secondary, significantly worse: switches vs pensieve_v12: +2.276 (p 1.6e-44)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.018 (p 3e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.221 (p 9.7e-111)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.457 (p 4.8e-134)
* secondary, significantly worse: smoothness penalty vs festive: +0.545 (p 7.6e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.233 (p 1.6e-105)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.214 (p 6.2e-84)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.200 (p 4.8e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.414 (p 2.5e-85)
* secondary, significantly worse: oscillations vs hlsjs: +3.863 (p 4.5e-126)
* secondary, significantly worse: oscillations vs festive: +3.775 (p 1e-125)
* secondary, significantly worse: oscillations vs robustmpc: +2.813 (p 3.1e-101)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.700 (p 7.7e-14)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.448 (p 2.5e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.194 (p 1e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.654 (p 5.4e-52)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.128 (p 0.2)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.025 (p 0.44)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.013 (p 0.57)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.009 (p 0.54)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.32)

### all / c_sf25: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.488 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.209 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.336 (p 0.0032)
* secondary, significantly worse: rebuffer s vs festive: +0.232 (p 0.039)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.503 (p 0.001)
* secondary, significantly worse: sessions with a stall vs bola: +0.035 (p 0.0059)
* secondary, significantly worse: sessions with a stall vs festive: +0.090 (p 4.7e-09)
* secondary, significantly worse: longest stall s vs bola: +0.457 (p 8.2e-06)
* secondary, significantly worse: longest stall s vs festive: +0.625 (p 0.00012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.843 (p 9e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.420 (p 0.011)
* secondary, significantly worse: switches vs hlsjs: +8.458 (p 1.2e-132)
* secondary, significantly worse: switches vs festive: +7.283 (p 2.5e-138)
* secondary, significantly worse: switches vs robustmpc: +3.535 (p 6e-79)
* secondary, significantly worse: switches vs pensieve_v12: +2.177 (p 1.4e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.919 (p 9.7e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.215 (p 1.5e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.450 (p 2.4e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.539 (p 3.9e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.226 (p 2.8e-99)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.208 (p 2.6e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.194 (p 6.6e-66)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.406 (p 4.8e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.856 (p 2e-123)
* secondary, significantly worse: oscillations vs festive: +3.767 (p 2e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.805 (p 1e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.692 (p 1.9e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.440 (p 9.3e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.127 (p 1.3e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.587 (p 2.9e-42)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.046 (p 0.053)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.027 (p 0.063)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.7)

### all / c_s1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.496 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.356 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.502 (p 0.0096)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.669 (p 0.0012)
* secondary, significantly worse: sessions with a stall vs bola: +0.033 (p 0.009)
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 9.2e-09)
* secondary, significantly worse: longest stall s vs bola: +0.548 (p 6.9e-06)
* secondary, significantly worse: longest stall s vs festive: +0.717 (p 9.4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.650 (p 3.7e-104)
* secondary, significantly worse: switches vs hlsjs: +8.265 (p 1.4e-132)
* secondary, significantly worse: switches vs festive: +7.090 (p 2e-138)
* secondary, significantly worse: switches vs robustmpc: +3.341 (p 3.4e-76)
* secondary, significantly worse: switches vs pensieve_v12: +1.984 (p 9.2e-37)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.726 (p 7.1e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.202 (p 8.6e-105)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.437 (p 3.2e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.525 (p 7.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.213 (p 8.1e-97)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.195 (p 1.3e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.180 (p 8.9e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.257 (p 4.3e-81)
* secondary, significantly worse: oscillations vs hlsjs: +3.706 (p 4e-123)
* secondary, significantly worse: oscillations vs festive: +3.618 (p 4.3e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.656 (p 2.8e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.543 (p 9.1e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.291 (p 1.9e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.121 (p 2.3e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.581 (p 1.3e-41)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.398 (p 0.061)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.036 (p 0.093)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.025 (p 0.086)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.226 (p 0.093)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.34)

### all / c_rb0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.469 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.131 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.308 (p 0.011)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.475 (p 0.0022)
* secondary, significantly worse: sessions with a stall vs bola: +0.033 (p 0.009)
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 9.2e-09)
* secondary, significantly worse: longest stall s vs bola: +0.463 (p 6.7e-06)
* secondary, significantly worse: longest stall s vs festive: +0.632 (p 7.5e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.768 (p 1e-105)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.345 (p 0.025)
* secondary, significantly worse: switches vs hlsjs: +8.383 (p 1.5e-132)
* secondary, significantly worse: switches vs festive: +7.208 (p 2e-138)
* secondary, significantly worse: switches vs robustmpc: +3.460 (p 1.1e-77)
* secondary, significantly worse: switches vs pensieve_v12: +2.102 (p 2.1e-39)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.844 (p 4.5e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.206 (p 2.4e-105)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.442 (p 3.2e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.530 (p 7.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.217 (p 2e-95)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.199 (p 2e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.185 (p 4.9e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.372 (p 2.2e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.821 (p 6.6e-123)
* secondary, significantly worse: oscillations vs festive: +3.733 (p 1e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.771 (p 2.6e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.658 (p 1.1e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.406 (p 2.4e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.129 (p 3.8e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.589 (p 8.5e-42)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.204 (p 0.087)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.041 (p 0.069)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.025 (p 0.086)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.28)

### all / cx_rb8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.496 vs best competitor -1.244
* scenario belgium_4g:train: 6.887 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.512 (p 0.0068)
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 3.2e-07)
* secondary, significantly worse: longest stall s vs bola: +0.432 (p 0.00037)
* secondary, significantly worse: longest stall s vs festive: +0.601 (p 0.0011)
* secondary, significantly worse: switches vs dashjs_throughput: +3.745 (p 4.1e-107)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.322 (p 0.033)
* secondary, significantly worse: switches vs hlsjs: +8.361 (p 1.2e-133)
* secondary, significantly worse: switches vs festive: +7.185 (p 3e-139)
* secondary, significantly worse: switches vs robustmpc: +3.437 (p 2.6e-80)
* secondary, significantly worse: switches vs pensieve_v12: +2.080 (p 5.1e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.821 (p 1.4e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.207 (p 6.5e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.442 (p 1.5e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.531 (p 7.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.218 (p 4.4e-100)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.200 (p 2.6e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.185 (p 7.5e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.268 (p 1.5e-81)
* secondary, significantly worse: oscillations vs hlsjs: +3.718 (p 6.5e-124)
* secondary, significantly worse: oscillations vs festive: +3.629 (p 7.1e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.668 (p 2.7e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.554 (p 2.6e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.303 (p 7.4e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.164 (p 1.1e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.624 (p 6.2e-49)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.345 (p 0.099)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.241 (p 0.23)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.028 (p 0.21)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.083)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.35)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.45)

### all / c_ff15_s1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.496 vs best competitor -1.244
* scenario belgium_4g:train: 7.138 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.389 (p 0.034)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.556 (p 0.0041)
* secondary, significantly worse: sessions with a stall vs bola: +0.025 (p 0.044)
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.485 (p 4.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.654 (p 0.00044)
* secondary, significantly worse: switches vs dashjs_throughput: +3.718 (p 3.6e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.295 (p 0.045)
* secondary, significantly worse: switches vs hlsjs: +8.333 (p 1.5e-133)
* secondary, significantly worse: switches vs festive: +7.158 (p 1.1e-138)
* secondary, significantly worse: switches vs robustmpc: +3.410 (p 3.6e-79)
* secondary, significantly worse: switches vs pensieve_v12: +2.052 (p 5.4e-39)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.794 (p 7.9e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.207 (p 3.9e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.442 (p 1.5e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.530 (p 7.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.218 (p 4.8e-100)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.200 (p 9.7e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.185 (p 2.1e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.282 (p 4.4e-82)
* secondary, significantly worse: oscillations vs hlsjs: +3.732 (p 4.5e-124)
* secondary, significantly worse: oscillations vs festive: +3.643 (p 4.9e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.681 (p 1.5e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.568 (p 1.4e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.316 (p 4.9e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.146 (p 1.7e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.607 (p 8.8e-46)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.286 (p 0.14)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.027 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.24)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.47)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| b_rb8 | 4.018 | 11.124 | 5.409 | 1.388 | 9/10 | 1 | 30 | 3 |
| c_rb8 | 4.013 | 11.134 | 5.416 | 1.364 | 9/10 | 1 | 29 | 3 |
| c_ff15 | 4.024 | 11.073 | 5.417 | 1.397 | 9/10 | 2 | 27 | 4 |
| c_ff2 | 4.019 | 10.998 | 5.407 | 1.406 | 9/10 | 3 | 27 | 5 |
| c_sf25 | 4.002 | 11.134 | 5.392 | 1.371 | 9/10 | 1 | 29 | 4 |
| c_s1 | 3.952 | 11.144 | 5.350 | 1.302 | 9/10 | 1 | 30 | 3 |
| c_rb0 | 4.037 | 11.131 | 5.443 | 1.387 | 9/10 | 1 | 29 | 3 |
| cx_rb8 | 3.964 | 11.069 | 5.348 | 1.344 | 9/10 | 2 | 27 | 3 |
| c_ff15_s1 | 3.969 | 11.083 | 5.347 | 1.354 | 9/10 | 1 | 27 | 3 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | b_rb8 | c_rb8 | c_ff15 | c_ff2 | c_sf25 | c_s1 | c_rb0 | cx_rb8 | c_ff15_s1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.335 | 4.403 | 4.267 | 4.213 | 4.471 | 4.710 | 4.407 | 4.531 | 4.555 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.632 | 0.625 | 0.614 | 0.600 | 0.644 | 0.629 | 0.629 | 0.617 | 0.619 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.327 | 0.325 | 0.317 | 0.307 | 0.331 | 0.325 | 0.325 | 0.312 | 0.317 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.551 | 3.592 | 3.505 | 3.461 | 3.603 | 3.734 | 3.602 | 3.618 | 3.649 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 11.278 | 11.253 | 11.314 | 11.364 | 11.290 | 11.046 | 11.205 | 11.115 | 11.108 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.695 | 0.693 | 0.696 | 0.701 | 0.699 | 0.681 | 0.688 | 0.685 | 0.685 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 4.014 | 4.008 | 4.020 | 4.014 | 4.044 | 3.836 | 4.000 | 3.834 | 3.854 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.624 | 6.639 | 6.610 | 6.592 | 6.657 | 6.667 | 6.660 | 6.625 | 6.637 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.030 | 3.031 | 3.035 | 3.040 | 3.037 | 3.036 | 3.036 | 3.041 | 3.040 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -0.043 | -0.096 | 0.009 | 0.042 | -0.154 | -0.370 | -0.075 | -0.233 | -0.246 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.269 | 2.267 | 2.274 | 2.277 | 2.269 | 2.261 | 2.291 | 2.268 | 2.268 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.324 | 3.320 | 3.328 | 3.318 | 3.304 | 3.271 | 3.350 | 3.280 | 3.283 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.935 | 1.935 | 1.936 | 1.915 | 1.906 | 1.908 | 1.974 | 1.910 | 1.912 |

### irish4g / E: failed checks

* mean hard vs bola: tie (+0.261, p 0.19)
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.671 (p 7.7e-34)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.759 (p 1.6e-08)
* secondary, significantly worse: rebuffer s vs festive: +2.574 (p 4.6e-26)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.751 (p 4.8e-36)
* secondary, significantly worse: stall events vs bola: +0.497 (p 3.5e-30)
* secondary, significantly worse: stall events vs dashjs_dynamic: +0.085 (p 0.012)
* secondary, significantly worse: stall events vs festive: +0.447 (p 9.7e-21)
* secondary, significantly worse: stall events vs robustmpc: +0.554 (p 2.7e-33)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2.1e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 3e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.3e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 3.9e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.5e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.3e-28)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.147 (p 5.1e-11)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.090 (p 2.8e-05)
* secondary, significantly worse: longest stall s vs bola: +1.816 (p 1.3e-29)
* secondary, significantly worse: longest stall s vs festive: +1.971 (p 8.7e-25)
* secondary, significantly worse: switches vs dashjs_throughput: +3.525 (p 6.6e-61)
* secondary, significantly worse: switches vs hlsjs: +8.763 (p 1.1e-89)
* secondary, significantly worse: switches vs festive: +7.636 (p 7.1e-95)
* secondary, significantly worse: switches vs robustmpc: +3.378 (p 7.6e-47)
* secondary, significantly worse: switches vs pensieve_v12: +2.275 (p 3e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.669 (p 3.2e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.296 (p 3.6e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.589 (p 1.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.687 (p 2.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.311 (p 1.5e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.314 (p 8.6e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.328 (p 5.1e-73)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.136 (p 1e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.720 (p 3.9e-83)
* secondary, significantly worse: oscillations vs festive: +3.649 (p 3.2e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.653 (p 2.4e-66)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.773 (p 1.8e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.858 (p 4.7e-15)
* secondary, significantly worse: QoE mu 50 vs bola: -0.984 (p 0.008)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.598 (p 3.9e-07)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.090 (p 0.019)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.065 (p 0.58)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.85)

### irish4g / b_rb8: failed checks

* scenario ireland_4g:train_B: 0.165 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.442 (p 0.00021)
* secondary, significantly worse: rebuffer s vs festive: +0.345 (p 0.0017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.522 (p 0.00022)
* secondary, significantly worse: stall events vs robustmpc: +0.066 (p 0.039)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00028)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 3.5e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.013)
* secondary, significantly worse: longest stall s vs bola: +0.621 (p 7e-07)
* secondary, significantly worse: longest stall s vs festive: +0.777 (p 2.5e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.763 (p 4.3e-74)
* secondary, significantly worse: switches vs hlsjs: +9.000 (p 3.2e-91)
* secondary, significantly worse: switches vs festive: +7.873 (p 1.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.615 (p 7.5e-56)
* secondary, significantly worse: switches vs pensieve_v12: +2.512 (p 1.1e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.907 (p 6.9e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.249 (p 4.3e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.542 (p 1.1e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.640 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.264 (p 1.3e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.268 (p 5.2e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.282 (p 1.3e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.310 (p 1.1e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.895 (p 1.6e-85)
* secondary, significantly worse: oscillations vs festive: +3.824 (p 1.7e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.827 (p 3.8e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.947 (p 3.3e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.032 (p 1.4e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.203 (p 6.1e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.724 (p 2.2e-33)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.021 (p 0.023)
* secondary, worse mean (n.s.): stall events vs bola: +0.008 (p 0.58)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.010 (p 0.51)

### irish4g / c_rb8: failed checks

* scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.510 (p 0.00027)
* secondary, significantly worse: rebuffer s vs festive: +0.413 (p 0.0019)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.590 (p 0.00048)
* secondary, significantly worse: sessions with a stall vs bola: +0.056 (p 0.0004)
* secondary, significantly worse: sessions with a stall vs festive: +0.131 (p 7.9e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.042 (p 0.016)
* secondary, significantly worse: longest stall s vs bola: +0.662 (p 8.9e-07)
* secondary, significantly worse: longest stall s vs festive: +0.818 (p 2.7e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.737 (p 1.4e-73)
* secondary, significantly worse: switches vs hlsjs: +8.975 (p 3.5e-91)
* secondary, significantly worse: switches vs festive: +7.847 (p 1.8e-94)
* secondary, significantly worse: switches vs robustmpc: +3.590 (p 5.2e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.486 (p 5.9e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.881 (p 6.7e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.247 (p 2e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.540 (p 2.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.638 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.262 (p 8.3e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.266 (p 4e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.280 (p 8.6e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.305 (p 2e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.890 (p 2.5e-85)
* secondary, significantly worse: oscillations vs festive: +3.819 (p 2.6e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.822 (p 9.8e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.942 (p 8.9e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.027 (p 5.1e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.188 (p 4.8e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.710 (p 1.2e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.020 (p 0.029)
* secondary, worse mean (n.s.): stall events vs bola: +0.002 (p 0.67)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.059 (p 0.053)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.009 (p 0.53)

### irish4g / c_ff15: failed checks

* per-session easy vs bba0: won 19/26, median +0.362, p 0.055
* scenario ireland_4g:train_B: 0.321 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.375 (p 0.0012)
* secondary, significantly worse: rebuffer s vs festive: +0.278 (p 0.0061)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.455 (p 0.0014)
* secondary, significantly worse: sessions with a stall vs bola: +0.047 (p 0.0023)
* secondary, significantly worse: sessions with a stall vs festive: +0.122 (p 6.6e-11)
* secondary, significantly worse: longest stall s vs bola: +0.575 (p 5.2e-06)
* secondary, significantly worse: longest stall s vs festive: +0.731 (p 1.4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.798 (p 7.2e-75)
* secondary, significantly worse: switches vs hlsjs: +9.036 (p 9.7e-92)
* secondary, significantly worse: switches vs festive: +7.908 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.651 (p 4.8e-57)
* secondary, significantly worse: switches vs pensieve_v12: +2.547 (p 1.6e-36)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.942 (p 1.4e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.251 (p 3.1e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.544 (p 7.2e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.641 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.265 (p 2.9e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.269 (p 5.8e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.283 (p 2.5e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.317 (p 9.7e-56)
* secondary, significantly worse: oscillations vs hlsjs: +3.902 (p 3.7e-86)
* secondary, significantly worse: oscillations vs festive: +3.831 (p 3.8e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.834 (p 1.6e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.954 (p 4e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.039 (p 2e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.218 (p 2.4e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.739 (p 1.3e-34)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.047 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.034 (p 0.055)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.016 (p 0.062)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.005 (p 0.84)

### irish4g / c_ff2: failed checks

* mean easy vs bba0: tie (+0.370, p 0.08)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.12
* scenario ireland_4g:train_B: 0.389 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.321 (p 0.0057)
* secondary, significantly worse: rebuffer s vs festive: +0.223 (p 0.017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.401 (p 0.0064)
* secondary, significantly worse: sessions with a stall vs bola: +0.037 (p 0.013)
* secondary, significantly worse: sessions with a stall vs festive: +0.112 (p 8.2e-10)
* secondary, significantly worse: longest stall s vs bola: +0.531 (p 3.4e-05)
* secondary, significantly worse: longest stall s vs festive: +0.687 (p 5.7e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.849 (p 3.3e-76)
* secondary, significantly worse: switches vs hlsjs: +9.086 (p 3.5e-92)
* secondary, significantly worse: switches vs festive: +7.959 (p 1.4e-94)
* secondary, significantly worse: switches vs robustmpc: +3.702 (p 1.5e-59)
* secondary, significantly worse: switches vs pensieve_v12: +2.598 (p 1.1e-37)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.993 (p 1.1e-48)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.256 (p 2.3e-76)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.549 (p 1.6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.647 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.271 (p 1.9e-76)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.274 (p 6.2e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.289 (p 4.5e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.310 (p 3.2e-56)
* secondary, significantly worse: oscillations vs hlsjs: +3.895 (p 2.3e-87)
* secondary, significantly worse: oscillations vs festive: +3.824 (p 2.8e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.827 (p 1.4e-70)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.947 (p 3.8e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.032 (p 1.2e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.235 (p 7.3e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.757 (p 9.1e-37)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.034 (p 0.27)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.17)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.014 (p 0.51)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.12)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.000 (p 0.95)

### irish4g / c_sf25: failed checks

* scenario ireland_4g:train_B: -0.209 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.578 (p 1.8e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.481 (p 0.00019)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.658 (p 5.4e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.078 (p 0.012)
* secondary, significantly worse: sessions with a stall vs bola: +0.061 (p 0.00014)
* secondary, significantly worse: sessions with a stall vs festive: +0.136 (p 1.5e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.047 (p 0.0079)
* secondary, significantly worse: longest stall s vs bola: +0.674 (p 4.3e-07)
* secondary, significantly worse: longest stall s vs festive: +0.829 (p 1.6e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.775 (p 7.1e-73)
* secondary, significantly worse: switches vs hlsjs: +9.012 (p 5.1e-91)
* secondary, significantly worse: switches vs festive: +7.885 (p 2.4e-94)
* secondary, significantly worse: switches vs robustmpc: +3.627 (p 2.1e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.524 (p 5.2e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.919 (p 4.2e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.253 (p 1.8e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.546 (p 2e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.644 (p 3.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.268 (p 1.2e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.272 (p 9.6e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.286 (p 9.4e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.341 (p 3.5e-56)
* secondary, significantly worse: oscillations vs hlsjs: +3.925 (p 1.6e-85)
* secondary, significantly worse: oscillations vs festive: +3.854 (p 1.2e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.858 (p 4.2e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.978 (p 8.1e-17)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.063 (p 8e-18)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.170 (p 4.3e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.692 (p 7.1e-31)
* secondary, worse mean (n.s.): stall events vs bola: +0.020 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.005 (p 0.79)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.014 (p 0.19)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.003 (p 0.77)

### irish4g / c_s1: failed checks

* scenario ireland_4g:train_B: -0.356 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.818 (p 0.00014)
* secondary, significantly worse: rebuffer s vs festive: +0.720 (p 0.00068)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.898 (p 0.00011)
* secondary, significantly worse: stall events vs robustmpc: +0.063 (p 0.032)
* secondary, significantly worse: sessions with a stall vs bola: +0.056 (p 0.00039)
* secondary, significantly worse: sessions with a stall vs festive: +0.131 (p 7.8e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.042 (p 0.016)
* secondary, significantly worse: longest stall s vs bola: +0.804 (p 3.6e-07)
* secondary, significantly worse: longest stall s vs festive: +0.960 (p 1.7e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.053 (p 6.3e-20)
* secondary, significantly worse: switches vs dashjs_throughput: +3.531 (p 1.2e-71)
* secondary, significantly worse: switches vs hlsjs: +8.768 (p 3.5e-91)
* secondary, significantly worse: switches vs festive: +7.641 (p 1.8e-94)
* secondary, significantly worse: switches vs robustmpc: +3.383 (p 3.1e-53)
* secondary, significantly worse: switches vs pensieve_v12: +2.280 (p 5.1e-32)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.675 (p 2.7e-43)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.236 (p 7e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.529 (p 2.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.627 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.251 (p 5.2e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.254 (p 8.7e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.268 (p 7.1e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.132 (p 3.1e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.717 (p 3.2e-85)
* secondary, significantly worse: oscillations vs festive: +3.646 (p 2.6e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.649 (p 1.5e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.769 (p 4.4e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.854 (p 1.1e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.160 (p 3.7e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.682 (p 3.8e-30)
* secondary, worse mean (n.s.): stall events vs bola: +0.005 (p 0.55)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.079)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.75)

### irish4g / c_rb0: failed checks

* scenario ireland_4g:train_B: -0.131 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.514 (p 0.00026)
* secondary, significantly worse: rebuffer s vs festive: +0.417 (p 0.0017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.594 (p 0.00025)
* secondary, significantly worse: stall events vs robustmpc: +0.063 (p 0.032)
* secondary, significantly worse: sessions with a stall vs bola: +0.056 (p 0.0004)
* secondary, significantly worse: sessions with a stall vs festive: +0.131 (p 7.9e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.042 (p 0.016)
* secondary, significantly worse: longest stall s vs bola: +0.673 (p 6.2e-07)
* secondary, significantly worse: longest stall s vs festive: +0.828 (p 2e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.690 (p 8.2e-73)
* secondary, significantly worse: switches vs hlsjs: +8.927 (p 3.2e-91)
* secondary, significantly worse: switches vs festive: +7.800 (p 1.8e-94)
* secondary, significantly worse: switches vs robustmpc: +3.542 (p 1.5e-54)
* secondary, significantly worse: switches vs pensieve_v12: +2.439 (p 2.9e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.834 (p 2.1e-45)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.242 (p 2e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.535 (p 1.9e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.633 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.257 (p 3.8e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.261 (p 7.9e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.275 (p 1.8e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.297 (p 2.7e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.881 (p 4.9e-85)
* secondary, significantly worse: oscillations vs festive: +3.810 (p 5.2e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.814 (p 1.1e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.934 (p 7.5e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.019 (p 4.1e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.168 (p 5.2e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.689 (p 3.9e-30)
* secondary, worse mean (n.s.): stall events vs bola: +0.005 (p 0.51)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.062)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.7)

### irish4g / cx_rb8: failed checks

* per-session easy vs bba0: won 20/26, median +0.362, p 0.052
* scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.639 (p 0.0019)
* secondary, significantly worse: rebuffer s vs festive: +0.541 (p 0.0048)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.718 (p 0.00058)
* secondary, significantly worse: sessions with a stall vs bola: +0.042 (p 0.0061)
* secondary, significantly worse: sessions with a stall vs festive: +0.117 (p 3.3e-10)
* secondary, significantly worse: longest stall s vs bola: +0.689 (p 9.4e-06)
* secondary, significantly worse: longest stall s vs festive: +0.844 (p 2.7e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.600 (p 5.8e-73)
* secondary, significantly worse: switches vs hlsjs: +8.837 (p 9.6e-92)
* secondary, significantly worse: switches vs festive: +7.710 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.453 (p 1.8e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.349 (p 1.5e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.744 (p 6.7e-45)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.239 (p 1e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.533 (p 7.2e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.630 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.254 (p 1.5e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.258 (p 7.7e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.272 (p 1.1e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.131 (p 6.6e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.715 (p 9e-86)
* secondary, significantly worse: oscillations vs festive: +3.644 (p 7.2e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.647 (p 3.1e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.768 (p 3e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.853 (p 6.3e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.203 (p 2.9e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.724 (p 2.8e-34)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.051 (p 0.089)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.029 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.17)

### irish4g / c_ff15_s1: failed checks

* scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.662 (p 0.00059)
* secondary, significantly worse: rebuffer s vs festive: +0.565 (p 0.0022)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.742 (p 0.00032)
* secondary, significantly worse: sessions with a stall vs bola: +0.047 (p 0.0022)
* secondary, significantly worse: sessions with a stall vs festive: +0.122 (p 6.6e-11)
* secondary, significantly worse: longest stall s vs bola: +0.720 (p 2e-06)
* secondary, significantly worse: longest stall s vs festive: +0.875 (p 8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.593 (p 6.2e-73)
* secondary, significantly worse: switches vs hlsjs: +8.831 (p 9.6e-92)
* secondary, significantly worse: switches vs festive: +7.703 (p 1.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.446 (p 1.7e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.342 (p 1.5e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.737 (p 4.5e-45)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.240 (p 1.2e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.533 (p 7.2e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.631 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.255 (p 1.5e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.258 (p 1.1e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.273 (p 2.1e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.151 (p 9.4e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.736 (p 4.5e-86)
* secondary, significantly worse: oscillations vs festive: +3.664 (p 3.6e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.668 (p 1.4e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.788 (p 1.3e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.873 (p 2.6e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.190 (p 2e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.711 (p 4.9e-33)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.053 (p 0.076)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.034 (p 0.055)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.14)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| b_rb8 | 3.119 | 14.319 | 3.632 | 0.805 | 12/14 | 5 | 18 | 9 |
| c_rb8 | 3.129 | 14.330 | 3.646 | 0.807 | 12/14 | 5 | 18 | 9 |
| c_ff15 | 3.113 | 14.330 | 3.624 | 0.802 | 12/14 | 5 | 18 | 9 |
| c_ff2 | 3.096 | 14.252 | 3.617 | 0.771 | 12/14 | 6 | 18 | 9 |
| c_sf25 | 3.148 | 14.330 | 3.663 | 0.831 | 12/14 | 5 | 17 | 10 |
| c_s1 | 3.146 | 14.330 | 3.655 | 0.842 | 12/14 | 5 | 17 | 10 |
| c_rb0 | 3.126 | 14.330 | 3.655 | 0.779 | 12/14 | 5 | 17 | 10 |
| cx_rb8 | 3.129 | 14.319 | 3.646 | 0.807 | 12/14 | 6 | 18 | 8 |
| c_ff15_s1 | 3.130 | 14.330 | 3.634 | 0.834 | 12/14 | 5 | 17 | 10 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | b_rb8 | c_rb8 | c_ff15 | c_ff2 | c_sf25 | c_s1 | c_rb0 | cx_rb8 | c_ff15_s1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.172 | 3.172 | 3.148 | 3.053 | 3.158 | 3.174 | 3.203 | 3.063 | 3.150 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.644 | 0.647 | 0.640 | 0.637 | 0.647 | 0.651 | 0.664 | 0.651 | 0.644 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.287 | 0.287 | 0.280 | 0.277 | 0.284 | 0.287 | 0.287 | 0.280 | 0.280 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.496 | 3.490 | 3.470 | 3.375 | 3.477 | 3.490 | 3.498 | 3.373 | 3.470 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.540 | 9.478 | 9.550 | 9.671 | 9.522 | 9.433 | 9.467 | 9.581 | 9.512 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.363 | 0.360 | 0.366 | 0.377 | 0.363 | 0.358 | 0.359 | 0.367 | 0.365 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.858 | 3.824 | 3.855 | 3.896 | 3.810 | 3.782 | 3.796 | 3.820 | 3.820 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.164 | 5.171 | 5.153 | 5.116 | 5.188 | 5.186 | 5.177 | 5.141 | 5.169 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.635 | 2.636 | 2.636 | 2.629 | 2.642 | 2.639 | 2.634 | 2.634 | 2.639 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.454 | -0.444 | -0.443 | -0.394 | -0.415 | -0.429 | -0.469 | -0.369 | -0.427 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.606 | 1.605 | 1.604 | 1.606 | 1.612 | 1.609 | 1.612 | 1.609 | 1.609 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.756 | 2.770 | 2.747 | 2.719 | 2.784 | 2.788 | 2.767 | 2.762 | 2.766 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.029 | 2.050 | 2.014 | 1.965 | 2.058 | 2.072 | 2.048 | 2.029 | 2.037 |

### v3pool / E: failed checks

* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 8.762 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.083 (p 0.00078)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.052 (p 0.026)
* secondary, significantly worse: switches vs dashjs_throughput: +3.713 (p 4e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.131 (p 0.0024)
* secondary, significantly worse: switches vs hlsjs: +7.059 (p 5.5e-40)
* secondary, significantly worse: switches vs festive: +5.785 (p 1.9e-42)
* secondary, significantly worse: switches vs robustmpc: +3.076 (p 2.1e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.201 (p 4.7e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.131 (p 6.8e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.248 (p 5.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.318 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.135 (p 2.1e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.072 (p 1.3e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.405 (p 2.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.578 (p 1.8e-38)
* secondary, significantly worse: oscillations vs festive: +3.453 (p 3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.564 (p 2.4e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.130 (p 0.00011)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.006 (p 1)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.351 (p 0.5)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.083 (p 0.096)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.43)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.000 (p 0.58)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.196 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.218 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs bola: +0.104 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.291 (p 0.15)

### v3pool / b_rb8: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 7.329 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.000 (p 2.7e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.419 (p 0.0002)
* secondary, significantly worse: switches vs hlsjs: +7.346 (p 1.3e-41)
* secondary, significantly worse: switches vs festive: +6.073 (p 3.4e-44)
* secondary, significantly worse: switches vs robustmpc: +3.363 (p 2.6e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.488 (p 5.9e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.138 (p 8.4e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.254 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.324 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.141 (p 2.4e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.078 (p 7.2e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.005 (p 0.00097)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.588 (p 7.2e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.474 (p 0.037)
* secondary, significantly worse: oscillations vs hlsjs: +3.761 (p 3.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.637 (p 4.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.747 (p 2.3e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.398 (p 2.9e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.200 (p 0.99)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.061)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.032 (p 0.87)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.228 (p 0.87)
* secondary, worse mean (n.s.): switches vs bola: +0.505 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs bola: +0.287 (p 0.11)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.156 (p 0.26)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.062 (p 0.96)

### v3pool / c_rb8: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.938 (p 4.7e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.356 (p 0.00033)
* secondary, significantly worse: switches vs hlsjs: +7.284 (p 2.2e-41)
* secondary, significantly worse: switches vs festive: +6.010 (p 1.1e-43)
* secondary, significantly worse: switches vs robustmpc: +3.301 (p 1e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.426 (p 2.6e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 1.2e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.251 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 1.2e-26)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.075 (p 1.4e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.002 (p 0.0028)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.554 (p 2.8e-29)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.439 (p 0.048)
* secondary, significantly worse: oscillations vs hlsjs: +3.727 (p 5.4e-39)
* secondary, significantly worse: oscillations vs festive: +3.602 (p 7.1e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.713 (p 4.7e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.391 (p 1.3e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.200 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.061)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.026 (p 0.98)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.222 (p 0.89)
* secondary, worse mean (n.s.): switches vs bola: +0.443 (p 0.16)
* secondary, worse mean (n.s.): oscillations vs bola: +0.253 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.121 (p 0.37)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.055 (p 0.98)

### v3pool / c_ff15: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.138 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.010 (p 1e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.429 (p 0.00016)
* secondary, significantly worse: switches vs hlsjs: +7.356 (p 9.8e-42)
* secondary, significantly worse: switches vs festive: +6.083 (p 7.1e-44)
* secondary, significantly worse: switches vs robustmpc: +3.374 (p 2.3e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.498 (p 8.1e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.140 (p 1.6e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.257 (p 5e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.327 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.144 (p 2e-28)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.081 (p 8.3e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.008 (p 0.0024)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.585 (p 9.8e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.471 (p 0.039)
* secondary, significantly worse: oscillations vs hlsjs: +3.758 (p 3.7e-39)
* secondary, significantly worse: oscillations vs festive: +3.633 (p 5e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.744 (p 2.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.408 (p 1.4e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.175 (p 0.85)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.006 (p 0.95)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.202 (p 0.73)
* secondary, worse mean (n.s.): switches vs bola: +0.516 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs bola: +0.284 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.152 (p 0.29)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.073 (p 0.67)

### v3pool / c_ff2: failed checks

* mean easy vs hlsjs: tie (+1.377, p 0.051)
* mean easy vs pensieve_ctrl13: tie (+0.224, p 0.17)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.082
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 6.715 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.131 (p 4.7e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.550 (p 4.2e-05)
* secondary, significantly worse: switches vs hlsjs: +7.478 (p 3.1e-42)
* secondary, significantly worse: switches vs festive: +6.204 (p 3.5e-44)
* secondary, significantly worse: switches vs robustmpc: +3.495 (p 5.5e-27)
* secondary, significantly worse: switches vs pensieve_v12: +1.619 (p 9.2e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.151 (p 1.6e-39)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.268 (p 7.2e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.338 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.155 (p 1.7e-30)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.092 (p 3e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.019 (p 0.00031)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.626 (p 1.8e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.512 (p 0.032)
* secondary, significantly worse: oscillations vs hlsjs: +3.799 (p 8.7e-40)
* secondary, significantly worse: oscillations vs festive: +3.675 (p 1.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.785 (p 6.3e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.446 (p 1.7e-19)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.081 (p 0.76)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.038 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.007 (p 0.81)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.107 (p 0.69)
* secondary, worse mean (n.s.): switches vs bola: +0.637 (p 0.069)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.028 (p 0.58)
* secondary, worse mean (n.s.): oscillations vs bola: +0.325 (p 0.11)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.194 (p 0.2)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.110 (p 0.28)

### v3pool / c_sf25: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.488 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.983 (p 4e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.401 (p 0.00025)
* secondary, significantly worse: switches vs hlsjs: +7.329 (p 1.4e-41)
* secondary, significantly worse: switches vs festive: +6.055 (p 6.9e-44)
* secondary, significantly worse: switches vs robustmpc: +3.346 (p 7.1e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.471 (p 1.2e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.137 (p 5.1e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.254 (p 2.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.324 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.141 (p 7e-28)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.078 (p 6.2e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.005 (p 0.00067)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.540 (p 3.7e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.713 (p 4.7e-39)
* secondary, significantly worse: oscillations vs festive: +3.588 (p 6.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.699 (p 7e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.374 (p 3e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.185 (p 0.85)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.045 (p 0.08)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.014 (p 0.61)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.014 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.209 (p 0.78)
* secondary, worse mean (n.s.): switches vs bola: +0.488 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs bola: +0.239 (p 0.16)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.426 (p 0.052)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.107 (p 0.43)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.038 (p 0.47)

### v3pool / c_s1: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.496 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.893 (p 9.2e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.311 (p 0.00055)
* secondary, significantly worse: switches vs hlsjs: +7.239 (p 2e-41)
* secondary, significantly worse: switches vs festive: +5.965 (p 1e-43)
* secondary, significantly worse: switches vs robustmpc: +3.256 (p 2.4e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.381 (p 6e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.132 (p 1.1e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.249 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.319 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.136 (p 1.2e-26)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.073 (p 2.4e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.000 (p 0.0027)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.512 (p 3.9e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.685 (p 5.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.561 (p 7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.671 (p 4.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.376 (p 2.4e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.202 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.062)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.026 (p 0.98)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.222 (p 0.88)
* secondary, worse mean (n.s.): switches vs bola: +0.398 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs bola: +0.211 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.398 (p 0.064)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.080 (p 0.46)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.040 (p 0.88)

### v3pool / c_rb0: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.469 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.927 (p 4.5e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.346 (p 0.00034)
* secondary, significantly worse: switches vs hlsjs: +7.273 (p 2.2e-41)
* secondary, significantly worse: switches vs festive: +6.000 (p 1.1e-43)
* secondary, significantly worse: switches vs robustmpc: +3.291 (p 1.7e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.415 (p 2.6e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 1.3e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.250 (p 3.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.320 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 1.5e-26)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.074 (p 8.1e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.001 (p 0.0031)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.526 (p 2e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.699 (p 5.4e-39)
* secondary, significantly worse: oscillations vs festive: +3.574 (p 6.9e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.685 (p 6.2e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.385 (p 3.2e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.231 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.063)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.034 (p 0.88)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.230 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.433 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs bola: +0.225 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.412 (p 0.059)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.093 (p 0.43)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.049 (p 1)

### v3pool / cx_rb8: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.15)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.496 vs best competitor -1.244
* scenario belgium_4g:train: 6.887 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.042 (p 2.2e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.460 (p 0.0001)
* secondary, significantly worse: switches vs hlsjs: +7.388 (p 4.6e-42)
* secondary, significantly worse: switches vs festive: +6.114 (p 2.1e-44)
* secondary, significantly worse: switches vs robustmpc: +3.405 (p 3.5e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.529 (p 2.1e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.141 (p 7.5e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.258 (p 4.5e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.328 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.144 (p 1.8e-28)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.081 (p 1.5e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.009 (p 0.0024)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.550 (p 5.8e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.436 (p 0.048)
* secondary, significantly worse: oscillations vs hlsjs: +3.723 (p 2.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.599 (p 3.4e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.709 (p 2.2e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.421 (p 1e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.091 (p 0.86)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.105 (p 0.73)
* secondary, worse mean (n.s.): switches vs bola: +0.547 (p 0.1)
* secondary, worse mean (n.s.): oscillations vs bola: +0.249 (p 0.16)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.118 (p 0.32)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.085 (p 0.8)

### v3pool / c_ff15_s1: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.496 vs best competitor -1.244
* scenario belgium_4g:train: 7.138 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.972 (p 1.9e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.391 (p 0.00024)
* secondary, significantly worse: switches vs hlsjs: +7.318 (p 9.1e-42)
* secondary, significantly worse: switches vs festive: +6.045 (p 7.1e-44)
* secondary, significantly worse: switches vs robustmpc: +3.336 (p 4.1e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.460 (p 1.5e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.139 (p 1.4e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.256 (p 4.2e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.326 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.142 (p 2e-28)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.079 (p 1.4e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.007 (p 0.0022)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.550 (p 1.3e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.723 (p 3.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.599 (p 4.9e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.709 (p 2.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.393 (p 2.6e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.177 (p 0.88)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.74)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.006 (p 0.95)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.202 (p 0.74)
* secondary, worse mean (n.s.): switches vs bola: +0.478 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs bola: +0.249 (p 0.16)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.436 (p 0.052)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.118 (p 0.33)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.057 (p 0.97)
