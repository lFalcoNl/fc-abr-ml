# v4 development run v4_d12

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
| x_sf2_ff15_st02 | 12.037 | 4.729 | 1.170 | 3.680 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| s1_ff15 | 11.991 | 4.739 | 1.182 | 3.688 |
| x_sf2_ff15 | 12.027 | 4.747 | 1.176 | 3.692 |
| x_sf2_ff1_st02 | 12.120 | 4.789 | 1.209 | 3.733 |
| x_sf25_ff15_st02 | 12.038 | 4.726 | 1.176 | 3.681 |
| x_sf2_ff15_st02_fas | 12.034 | 4.731 | 1.168 | 3.680 |
| x_sf2_ff15_st02_s0 | 12.021 | 4.768 | **1.232** | 3.726 |
| x_sf2_ff2_st02 | 11.974 | 4.709 | 1.182 | 3.670 |
| x_sf2_st02 | 11.947 | 4.683 | 1.155 | 3.644 |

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
| x_sf2_ff15_st02 | 14.406 | 14.190 | 11.769 | 12.015 | 0.346 | -1.494 | 6.119 | -1.922 | -5.850 | 0.637 | 11.400 | 12.740 | 6.754 | -0.912 | 14.639 | 9.493 | 6.933 | 9.018 | 4.101 | 2.924 | 2.046 | -0.138 | 3.298 | -5.028 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| s1_ff15 | 14.284 | 14.190 | 11.431 | 11.835 | 0.705 | -1.408 | 6.082 | -1.991 | -5.907 | 0.508 | 11.402 | 12.654 | 6.815 | -0.865 | 14.639 | 9.440 | 6.970 | 8.988 | 4.133 | 2.840 | 2.007 | -0.150 | 3.325 | -4.866 |
| x_sf2_ff15 | 14.406 | 14.190 | 11.769 | 12.002 | 0.326 | -1.408 | 6.114 | -1.980 | -5.907 | 0.519 | 11.400 | 12.740 | 6.754 | -0.881 | 14.639 | 9.472 | 6.933 | 9.025 | 4.125 | 2.874 | 2.020 | -0.136 | 3.340 | -5.020 |
| x_sf2_ff1_st02 | 14.420 | 14.190 | 11.896 | 12.279 | 0.346 | -1.494 | 6.273 | -1.922 | -5.850 | 0.637 | 11.179 | 12.922 | 7.427 | -0.912 | 14.761 | 9.604 | 7.002 | 9.165 | 4.111 | 2.987 | 2.048 | -0.284 | 3.359 | -4.986 |
| x_sf25_ff15_st02 | 14.406 | 14.196 | 11.769 | 12.019 | 0.542 | -1.478 | 6.133 | -1.864 | -5.850 | 0.676 | 11.400 | 12.740 | 6.754 | -0.911 | 14.639 | 9.493 | 6.945 | 9.026 | 4.081 | 2.971 | 2.077 | -0.118 | 3.285 | -5.061 |
| x_sf2_ff15_st02_fas | 14.406 | 14.190 | 11.769 | 11.992 | 0.346 | -1.506 | 6.100 | -1.940 | -5.855 | 0.637 | 11.366 | 12.740 | 6.754 | -0.912 | 14.639 | 9.486 | 6.933 | 8.982 | 4.121 | 2.904 | 2.046 | -0.140 | 3.303 | -5.014 |
| x_sf2_ff15_st02_s0 | 14.406 | 14.190 | 11.688 | 11.964 | 0.346 | -1.502 | 6.027 | -1.933 | -5.850 | 0.637 | 11.578 | 12.734 | 6.744 | -0.912 | 14.639 | 9.459 | 6.901 | 8.972 | 4.209 | 2.893 | 2.041 | 0.335 | 3.408 | -4.927 |
| x_sf2_ff2_st02 | 14.284 | 14.190 | 11.411 | 11.972 | 0.346 | -1.494 | 6.063 | -1.922 | -5.850 | 0.637 | 11.346 | 12.654 | 6.666 | -0.912 | 14.578 | 9.431 | 6.933 | 8.953 | 4.101 | 3.028 | 2.046 | -0.143 | 3.284 | -4.890 |
| x_sf2_st02 | 14.284 | 13.994 | 11.431 | 11.756 | 0.346 | -1.494 | 5.975 | -1.922 | -5.850 | 0.637 | 11.223 | 12.654 | 6.666 | -0.912 | 14.578 | 9.431 | 6.933 | 8.921 | 4.094 | 2.886 | 2.046 | -0.143 | 3.264 | -4.911 |

x_sf2_ff15_st02: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
s1_ff15: above the best competitor in 18/24 scenarios (not in: norway_3g:train, norway_3g:metro, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
x_sf2_ff15: above the best competitor in 18/24 scenarios (not in: norway_3g:train, norway_3g:metro, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
x_sf2_ff1_st02: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
x_sf25_ff15_st02: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
x_sf2_ff15_st02_fas: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
x_sf2_ff15_st02_s0: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
x_sf2_ff2_st02: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
x_sf2_st02: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)

## x_sf2_ff15_st02 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.644 | [+1.498, +1.797] | 754/879 | 3.3e-82 | 4e-113 | BETTER |
| pooled | bola | +0.820 | [+0.660, +0.958] | 664/879 | 1.9e-25 | 2.9e-68 | BETTER |
| pooled | dashjs_dynamic | +2.124 | [+1.956, +2.288] | 816/879 | 3.5e-102 | 8.1e-130 | BETTER |
| pooled | bba0 | +9.176 | [+8.282, +10.101] | 729/879 | 2.5e-71 | 1.5e-102 | BETTER |
| pooled | hlsjs | +3.862 | [+3.332, +4.418] | 717/879 | 3.5e-39 | 3.4e-93 | BETTER |
| pooled | festive | +4.669 | [+4.284, +5.039] | 770/879 | 7.1e-99 | 6.9e-112 | BETTER |
| pooled | robustmpc | +0.797 | [+0.637, +0.931] | 735/879 | 2.3e-24 | 1.2e-84 | BETTER |
| pooled | pensieve_v12 | +1.632 | [+1.355, +1.937] | 685/879 | 8.8e-26 | 7.4e-54 | BETTER |
| pooled | pensieve_ctrl13 | +1.674 | [+1.380, +1.983] | 686/879 | 8.3e-26 | 2e-52 | BETTER |
| easy | dashjs_throughput | +1.113 | [+0.815, +1.411] | 31/37 | 1.3e-08 | 4.1e-08 | BETTER |
| easy | bola | +2.017 | [+1.614, +2.440] | 37/37 | 3.2e-11 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.498 | [+2.033, +2.965] | 36/37 | 2.2e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.534 | [+0.204, +0.869] | 30/37 | 0.004 | 0.0034 | BETTER |
| easy | hlsjs | +2.222 | [+1.375, +3.136] | 27/37 | 3.1e-05 | 5.2e-05 | BETTER |
| easy | festive | +11.799 | [+10.750, +12.788] | 37/37 | 3e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.518 | [+1.201, +1.832] | 36/37 | 3.7e-11 | 1.3e-10 | BETTER |
| easy | pensieve_v12 | +1.571 | [+0.697, +2.585] | 30/37 | 0.0032 | 0.00014 | BETTER |
| easy | pensieve_ctrl13 | +1.425 | [+0.576, +2.379] | 28/37 | 0.0044 | 0.0014 | BETTER |
| medium | dashjs_throughput | +1.640 | [+1.460, +1.836] | 432/507 | 1e-50 | 3.7e-64 | BETTER |
| medium | bola | +0.922 | [+0.689, +1.105] | 390/507 | 9.4e-17 | 2.5e-43 | BETTER |
| medium | dashjs_dynamic | +2.239 | [+1.997, +2.465] | 473/507 | 2.3e-59 | 1.4e-76 | BETTER |
| medium | bba0 | +9.512 | [+8.332, +10.759] | 416/507 | 4.8e-43 | 1.1e-59 | BETTER |
| medium | hlsjs | +3.907 | [+3.248, +4.598] | 403/507 | 4.1e-26 | 3.4e-51 | BETTER |
| medium | festive | +5.299 | [+4.782, +5.806] | 444/507 | 1.6e-68 | 9.6e-67 | BETTER |
| medium | robustmpc | +0.799 | [+0.573, +0.975] | 421/507 | 4.2e-14 | 9.4e-48 | BETTER |
| medium | pensieve_v12 | +1.740 | [+1.329, +2.179] | 371/507 | 9.5e-15 | 1.3e-24 | BETTER |
| medium | pensieve_ctrl13 | +1.749 | [+1.335, +2.186] | 370/507 | 6.3e-15 | 5.5e-22 | BETTER |
| hard | dashjs_throughput | +1.709 | [+1.445, +1.979] | 291/335 | 7.3e-30 | 4e-46 | BETTER |
| hard | bola | +0.533 | [+0.311, +0.743] | 237/335 | 2.6e-06 | 6.3e-20 | BETTER |
| hard | dashjs_dynamic | +1.908 | [+1.654, +2.160] | 307/335 | 1.6e-37 | 1.4e-49 | BETTER |
| hard | bba0 | +9.621 | [+8.173, +11.115] | 283/335 | 5.8e-30 | 2.7e-43 | BETTER |
| hard | hlsjs | +3.974 | [+3.045, +5.061] | 287/335 | 8.1e-14 | 2.1e-40 | BETTER |
| hard | festive | +2.929 | [+2.405, +3.453] | 289/335 | 2.8e-23 | 3.3e-40 | BETTER |
| hard | robustmpc | +0.713 | [+0.464, +0.926] | 278/335 | 1.3e-08 | 4.2e-33 | BETTER |
| hard | pensieve_v12 | +1.475 | [+1.071, +1.903] | 284/335 | 1.4e-11 | 7.6e-29 | BETTER |
| hard | pensieve_ctrl13 | +1.589 | [+1.139, +2.042] | 288/335 | 2.6e-11 | 1e-31 | BETTER |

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
| x_sf2_ff15_st02 | 3.680 | 2.462 | -1.692 | -11.171 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| s1_ff15 | 3.688 | 2.444 | -1.540 | -11.013 |
| x_sf2_ff15 | 3.692 | 2.447 | -1.586 | -11.096 |
| x_sf2_ff1_st02 | 3.733 | 2.424 | -1.687 | -11.138 |
| x_sf25_ff15_st02 | 3.681 | 2.513 | -1.716 | -11.202 |
| x_sf2_ff15_st02_fas | 3.680 | 2.462 | -1.682 | -11.151 |
| x_sf2_ff15_st02_s0 | 3.726 | 2.487 | -1.687 | -10.542 |
| x_sf2_ff2_st02 | 3.670 | 2.527 | -1.687 | -11.174 |
| x_sf2_st02 | 3.644 | 2.533 | -1.687 | -11.182 |

x_sf2_ff15_st02 CVaR10 minus each competitor's: dashjs_throughput +3.833, bola -0.213, dashjs_dynamic +3.135, bba0 +36.896, hlsjs +13.218, festive +1.073, robustmpc -0.792, pensieve_v12 +4.386, pensieve_ctrl13 +4.917

## Every benchmark metric, pooled (mean per session; last columns: x_sf2_ff15_st02 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | x_sf2_ff15_st02 | E | s1_ff15 | x_sf2_ff15 | x_sf2_ff1_st02 | x_sf25_ff15_st02 | x_sf2_ff15_st02_fas | x_sf2_ff15_st02_s0 | x_sf2_ff2_st02 | x_sf2_st02 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.680 | 3.785 | 3.688 | 3.692 | 3.733 | 3.681 | 3.680 | 3.726 | 3.670 | 3.644 | +0.797 | 4.9e-85 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.059 | 5.497 | 5.033 | 5.049 | 5.145 | 5.068 | 5.054 | 5.046 | 5.038 | 5.012 | +0.770 | 1.8e-102 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.327 | -1.189 | -0.219 | -0.249 | -0.368 | -0.348 | -0.312 | -0.110 | -0.305 | -0.331 | +0.872 | 6.9e-62 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.069 | 2.073 | 2.055 | 2.059 | 2.071 | 2.072 | 2.066 | 2.070 | 2.069 | 2.067 | +0.120 | 1.2e-57 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.576 | 8.862 | 8.543 | 8.547 | 8.606 | 8.625 | 8.563 | 8.553 | 8.572 | 8.563 | +0.813 | 1.4e-89 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.911 | 2.916 | 2.907 | 2.906 | 2.905 | 2.917 | 2.909 | 2.905 | 2.912 | 2.913 | +0.137 | 1.3e-74 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.149 | 6.741 | 6.109 | 6.119 | 6.220 | 6.166 | 6.141 | 6.121 | 6.133 | 6.116 | +0.982 | 2.9e-133 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.577 | 0.641 | 0.558 | 0.560 | 0.581 | 0.583 | 0.574 | 0.574 | 0.576 | 0.576 | +0.101 | 9.7e-134 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 55.9% | 58.6% | 55.4% | 55.4% | 56.0% | 56.7% | 55.7% | 55.6% | 55.8% | 55.9% | +0.056 | 3e-52 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 4.105 | 5.499 | 3.961 | 4.011 | 4.241 | 4.137 | 4.085 | 3.858 | 4.059 | 4.058 | +0.569 | 0.0041 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.642 | 0.999 | 0.581 | 0.600 | 0.683 | 0.653 | 0.635 | 0.625 | 0.635 | 0.633 | +0.042 | 0.088 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 30.1% | 46.8% | 27.0% | 27.9% | 32.8% | 30.5% | 30.1% | 30.1% | 29.7% | 29.5% | +0.014 | 0.34 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.015 | 0.021 | 0.014 | 0.014 | 0.016 | 0.015 | 0.015 | 0.014 | 0.015 | 0.015 | +0.002 | 0.0041 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 6.9e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.622 | 10.453 | 10.414 | 10.217 | 10.347 | 10.696 | 10.588 | 10.792 | 10.701 | 10.782 | +3.448 | 7.8e-81 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.583 | 0.615 | 0.582 | 0.572 | 0.557 | 0.589 | 0.582 | 0.590 | 0.592 | 0.601 | +0.221 | 4.1e-100 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.149 | 6.741 | 6.109 | 6.119 | 6.220 | 6.166 | 6.141 | 6.121 | 6.133 | 6.116 | +0.982 | 2.9e-133 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.886 | 2.341 | 1.839 | 1.855 | 1.930 | 1.896 | 1.879 | 1.805 | 1.871 | 1.870 | -0.036 | 1.5e-28 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.583 | 0.615 | 0.582 | 0.572 | 0.557 | 0.589 | 0.582 | 0.590 | 0.592 | 0.601 | +0.221 | 4.1e-100 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.169 | 3.251 | 3.157 | 3.159 | 3.175 | 3.179 | 3.165 | 3.158 | 3.168 | 3.169 | +0.167 | 1.5e-83 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.341 | 4.197 | 4.362 | 4.356 | 4.322 | 4.337 | 4.343 | 4.346 | 4.344 | 4.344 | -0.010 | 2e-13 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.196 | 0.305 | 0.178 | 0.183 | 0.209 | 0.200 | 0.194 | 0.191 | 0.194 | 0.193 | +0.013 | 0.061 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.550 | 4.324 | 3.498 | 3.507 | 3.641 | 3.555 | 3.563 | 3.452 | 3.510 | 3.509 | -0.181 | 1.4e-36 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.083 | 3.533 | 2.992 | 3.078 | 3.186 | 3.087 | 3.082 | 3.061 | 3.020 | 2.947 | +0.779 | 1.2e-20 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.0% | 13.0% | 13.1% | 13.0% | 13.0% | 13.0% | 13.0% | 13.0% | 13.0% | 13.0% | +0.011 | 3e-18 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.697 | 1.849 | 1.639 | 1.672 | 1.732 | 1.700 | 1.694 | 1.695 | 1.680 | 1.651 | +0.305 | 3.4e-66 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.853 | 3.785 | 3.692 | 3.564 | 3.736 | 3.870 | 3.825 | 3.970 | 3.885 | 3.925 | +2.692 | 4e-99 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 150.800 | 165.317 | 149.822 | 150.064 | 152.545 | 151.222 | 150.615 | 150.103 | 150.402 | 149.989 | +24.074 | 2.9e-133 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.333 | 10.756 | 11.478 | 11.459 | 11.281 | 11.294 | 11.350 | 11.356 | 11.342 | 11.349 | -0.437 | 2e-104 | worse |
| decision time ms | 0.019 | 0.023 | 0.024 | 0.017 | 0.020 | 0.023 | 1.981 | 0.500 | 0.497 | 22.874 | 22.784 | 22.755 | 22.758 | 22.944 | 22.799 | 22.853 | 22.805 | 22.722 | 22.742 | +20.893 | 5.6e-144 | worse |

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
| s1_ff15 | 4.655 / 0.247 / 3.15 | 0.856 / 0.198 / 1.34 | 5.041 / 0.233 / 4.84 | 3.967 / 0.293 / 4.49 |
| x_sf2_ff15 | 4.660 / 0.274 / 3.34 | 0.846 / 0.214 / 1.39 | 5.114 / 0.233 / 4.85 | 3.964 / 0.300 / 4.53 |
| x_sf2_ff15_st02 | 4.667 / 0.288 / 3.42 | 0.819 / 0.278 / 1.54 | 5.127 / 0.278 / 4.89 | 3.949 / 0.312 / 4.62 |
| x_sf2_ff1_st02 | 4.778 / 0.315 / 3.43 | 0.857 / 0.278 / 1.57 | 5.230 / 0.289 / 4.77 | 3.990 / 0.346 / 4.83 |
| x_sf25_ff15_st02 | 4.709 / 0.274 / 3.34 | 0.820 / 0.278 / 1.54 | 5.143 / 0.278 / 4.91 | 3.942 / 0.319 / 4.67 |
| x_sf2_ff15_st02_fas | 4.662 / 0.288 / 3.42 | 0.818 / 0.278 / 1.52 | 5.104 / 0.278 / 4.89 | 3.953 / 0.312 / 4.59 |
| x_sf2_ff15_st02_s0 | 4.631 / 0.288 / 3.41 | 0.824 / 0.278 / 1.50 | 5.085 / 0.278 / 4.96 | 4.026 / 0.312 / 4.25 |
| x_sf2_ff2_st02 | 4.609 / 0.288 / 3.42 | 0.807 / 0.278 / 1.53 | 5.099 / 0.267 / 4.88 | 3.948 / 0.307 / 4.55 |
| x_sf2_st02 | 4.539 / 0.288 / 3.42 | 0.803 / 0.278 / 1.53 | 5.011 / 0.256 / 4.84 | 3.931 / 0.305 / 4.56 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| s1_ff15 | 3.688 | 11.991 | 4.739 | 1.182 | 18/24 | 11 | 23 | 5 |
| x_sf2_ff15 | 3.692 | 12.027 | 4.747 | 1.176 | 18/24 | 8 | 23 | 4 |
| x_sf2_ff15_st02 | 3.680 | 12.037 | 4.729 | 1.170 | 20/24 | 5 | 26 | 4 |
| x_sf2_ff1_st02 | 3.733 | 12.120 | 4.789 | 1.209 | 20/24 | 5 | 29 | 4 |
| x_sf25_ff15_st02 | 3.681 | 12.038 | 4.726 | 1.176 | 20/24 | 5 | 28 | 2 |
| x_sf2_ff15_st02_fas | 3.680 | 12.034 | 4.731 | 1.168 | 20/24 | 5 | 25 | 6 |
| x_sf2_ff15_st02_s0 | 3.726 | 12.021 | 4.768 | 1.232 | 21/24 | 4 | 25 | 6 |
| x_sf2_ff2_st02 | 3.670 | 11.974 | 4.709 | 1.182 | 20/24 | 5 | 25 | 5 |
| x_sf2_st02 | 3.644 | 11.947 | 4.683 | 1.155 | 20/24 | 7 | 25 | 5 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | s1_ff15 | x_sf2_ff15 | x_sf2_ff15_st02 | x_sf2_ff1_st02 | x_sf25_ff15_st02 | x_sf2_ff15_st02_fas | x_sf2_ff15_st02_s0 | x_sf2_ff2_st02 | x_sf2_st02 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 3.961 | 4.011 | 4.105 | 4.241 | 4.137 | 4.085 | 3.858 | 4.059 | 4.058 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.581 | 0.600 | 0.642 | 0.683 | 0.653 | 0.635 | 0.625 | 0.635 | 0.633 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.270 | 0.279 | 0.301 | 0.328 | 0.305 | 0.301 | 0.301 | 0.297 | 0.295 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.498 | 3.507 | 3.550 | 3.641 | 3.555 | 3.563 | 3.452 | 3.510 | 3.509 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.414 | 10.217 | 10.622 | 10.347 | 10.696 | 10.588 | 10.792 | 10.701 | 10.782 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.582 | 0.572 | 0.583 | 0.557 | 0.589 | 0.582 | 0.590 | 0.592 | 0.601 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.692 | 3.564 | 3.853 | 3.736 | 3.870 | 3.825 | 3.970 | 3.885 | 3.925 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.109 | 6.119 | 6.149 | 6.220 | 6.166 | 6.141 | 6.121 | 6.133 | 6.116 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.907 | 2.906 | 2.911 | 2.905 | 2.917 | 2.909 | 2.905 | 2.912 | 2.913 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.219 | -0.249 | -0.327 | -0.368 | -0.348 | -0.312 | -0.110 | -0.305 | -0.331 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.055 | 2.059 | 2.069 | 2.071 | 2.072 | 2.066 | 2.070 | 2.069 | 2.067 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.106 | 3.121 | 3.097 | 3.177 | 3.092 | 3.099 | 3.136 | 3.079 | 3.043 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 1.943 | 1.977 | 1.931 | 2.064 | 1.914 | 1.935 | 1.956 | 1.895 | 1.840 |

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

### all / s1_ff15: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:train: -1.408 vs best competitor -1.244
* scenario norway_3g:metro: -5.907 vs best competitor -5.879
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* scenario belgium_4g:train: 6.815 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.044 (p 0.0024)
* secondary, significantly worse: longest stall s vs bola: +0.393 (p 0.0014)
* secondary, significantly worse: longest stall s vs festive: +0.562 (p 0.0051)
* secondary, significantly worse: switches vs dashjs_throughput: +3.548 (p 5.3e-109)
* secondary, significantly worse: switches vs hlsjs: +8.164 (p 4.9e-135)
* secondary, significantly worse: switches vs festive: +6.989 (p 1.6e-139)
* secondary, significantly worse: switches vs robustmpc: +3.240 (p 2.1e-80)
* secondary, significantly worse: switches vs pensieve_v12: +1.883 (p 1.7e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.625 (p 7e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 5.1e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 6.4e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.532 (p 1e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.220 (p 1.7e-102)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.202 (p 1.3e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.187 (p 2.4e-58)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.131 (p 1.1e-78)
* secondary, significantly worse: oscillations vs hlsjs: +3.580 (p 5.9e-126)
* secondary, significantly worse: oscillations vs festive: +3.491 (p 8.8e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.530 (p 6.2e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.416 (p 1.3e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.165 (p 0.00039)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.192 (p 1.4e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.652 (p 1.1e-52)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.258 (p 0.75)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.154 (p 0.73)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.425 (p 0.3)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.125 (p 0.18)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.31)

### all / x_sf2_ff15: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:train: -1.408 vs best competitor -1.244
* scenario norway_3g:metro: -5.907 vs best competitor -5.879
* scenario norway_3g:car: 0.519 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.136 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.053 (p 0.00028)
* secondary, significantly worse: longest stall s vs bola: +0.402 (p 0.0013)
* secondary, significantly worse: longest stall s vs festive: +0.571 (p 0.0029)
* secondary, significantly worse: switches vs dashjs_throughput: +3.352 (p 4.2e-103)
* secondary, significantly worse: switches vs hlsjs: +7.967 (p 7.8e-134)
* secondary, significantly worse: switches vs festive: +6.792 (p 1.5e-138)
* secondary, significantly worse: switches vs robustmpc: +3.043 (p 4.1e-73)
* secondary, significantly worse: switches vs pensieve_v12: +1.686 (p 3e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.428 (p 3.6e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.198 (p 3e-101)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.434 (p 2.8e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.522 (p 1e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.210 (p 1.7e-93)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.191 (p 7.5e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.177 (p 2.4e-54)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.003 (p 5.5e-74)
* secondary, significantly worse: oscillations vs hlsjs: +3.453 (p 1.7e-122)
* secondary, significantly worse: oscillations vs festive: +3.364 (p 9.9e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.403 (p 2.8e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.289 (p 0.00017)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.038 (p 0.018)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.182 (p 5.3e-22)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.642 (p 1.4e-50)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.307 (p 0.68)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.203 (p 0.99)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.474 (p 0.15)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.26)

### all / x_sf2_ff15_st02: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.402 (p 0.047)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.569 (p 0.0041)
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 2.7e-07)
* secondary, significantly worse: longest stall s vs bola: +0.445 (p 6.8e-05)
* secondary, significantly worse: longest stall s vs festive: +0.613 (p 0.0006)
* secondary, significantly worse: switches vs dashjs_throughput: +3.757 (p 9e-107)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.333 (p 0.031)
* secondary, significantly worse: switches vs hlsjs: +8.372 (p 3.4e-134)
* secondary, significantly worse: switches vs festive: +7.197 (p 2.9e-139)
* secondary, significantly worse: switches vs robustmpc: +3.448 (p 1.1e-80)
* secondary, significantly worse: switches vs pensieve_v12: +2.091 (p 3.4e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.833 (p 2.7e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.210 (p 5.4e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.445 (p 9.9e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.533 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 4.7e-100)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.203 (p 7.2e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.188 (p 2.6e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.292 (p 2.2e-82)
* secondary, significantly worse: oscillations vs hlsjs: +3.742 (p 3.1e-124)
* secondary, significantly worse: oscillations vs festive: +3.653 (p 3.4e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.692 (p 4.9e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.578 (p 6.4e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.327 (p 2.6e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.152 (p 3.2e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.612 (p 3.8e-48)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.298 (p 0.18)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.042 (p 0.09)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.082)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.35)

### all / x_sf2_ff1_st02: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* scenario belgium_4g:train: 7.427 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.284 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.538 (p 0.00039)
* secondary, significantly worse: rebuffer s vs festive: +0.434 (p 0.016)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.705 (p 1.6e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.083 (p 0.0011)
* secondary, significantly worse: sessions with a stall vs bola: +0.048 (p 0.0003)
* secondary, significantly worse: sessions with a stall vs festive: +0.102 (p 7e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.040 (p 0.0075)
* secondary, significantly worse: longest stall s vs bola: +0.536 (p 5.9e-08)
* secondary, significantly worse: longest stall s vs festive: +0.705 (p 2.1e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.481 (p 5.7e-96)
* secondary, significantly worse: switches vs hlsjs: +8.097 (p 5.4e-132)
* secondary, significantly worse: switches vs festive: +6.922 (p 1.9e-138)
* secondary, significantly worse: switches vs robustmpc: +3.173 (p 6.9e-70)
* secondary, significantly worse: switches vs pensieve_v12: +1.816 (p 7.9e-32)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.557 (p 2.6e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.183 (p 6.9e-94)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.419 (p 4.1e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.507 (p 7.4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.194 (p 1.5e-85)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.176 (p 6.7e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.162 (p 1.2e-57)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.175 (p 8.1e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.625 (p 7.2e-122)
* secondary, significantly worse: oscillations vs festive: +3.536 (p 1.3e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.575 (p 8.8e-95)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.461 (p 5.9e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.209 (p 0.00027)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.081 (p 0.00019)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.541 (p 3e-38)
* secondary, worse mean (n.s.): stall events vs bola: +0.017 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.008 (p 0.58)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.058 (p 0.31)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.29)

### all / x_sf25_ff15_st02: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.118 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.434 (p 0.015)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.601 (p 0.0011)
* secondary, significantly worse: stall events vs robustmpc: +0.053 (p 0.028)
* secondary, significantly worse: sessions with a stall vs bola: +0.025 (p 0.047)
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 1.2e-07)
* secondary, significantly worse: longest stall s vs bola: +0.450 (p 4.5e-05)
* secondary, significantly worse: longest stall s vs festive: +0.619 (p 0.00049)
* secondary, significantly worse: switches vs dashjs_throughput: +3.830 (p 1.7e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.407 (p 0.015)
* secondary, significantly worse: switches vs hlsjs: +8.446 (p 4e-134)
* secondary, significantly worse: switches vs festive: +7.271 (p 5e-139)
* secondary, significantly worse: switches vs robustmpc: +3.522 (p 6.7e-82)
* secondary, significantly worse: switches vs pensieve_v12: +2.165 (p 2.8e-41)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.907 (p 4.9e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.216 (p 8.9e-109)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.451 (p 8e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.539 (p 4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.227 (p 9.6e-102)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.209 (p 2.2e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.194 (p 1.6e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.309 (p 1.8e-82)
* secondary, significantly worse: oscillations vs hlsjs: +3.759 (p 3.9e-124)
* secondary, significantly worse: oscillations vs festive: +3.670 (p 2.4e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.709 (p 1.9e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.595 (p 2.5e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.344 (p 1.7e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.135 (p 7.3e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.595 (p 4.6e-47)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.330 (p 0.093)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.25)

### all / x_sf2_ff15_st02_fas: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.506 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.366 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.140 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.548 (p 0.0056)
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 2.7e-07)
* secondary, significantly worse: longest stall s vs bola: +0.457 (p 6.9e-05)
* secondary, significantly worse: longest stall s vs festive: +0.626 (p 0.00036)
* secondary, significantly worse: switches vs dashjs_throughput: +3.722 (p 3.1e-107)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.299 (p 0.041)
* secondary, significantly worse: switches vs hlsjs: +8.338 (p 4.5e-134)
* secondary, significantly worse: switches vs festive: +7.163 (p 2.9e-139)
* secondary, significantly worse: switches vs robustmpc: +3.414 (p 1.1e-80)
* secondary, significantly worse: switches vs pensieve_v12: +2.057 (p 8.5e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.799 (p 2.9e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 1.4e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 1.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.532 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.220 (p 4.8e-100)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.202 (p 2.2e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.187 (p 3.2e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.264 (p 8.8e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.713 (p 3e-124)
* secondary, significantly worse: oscillations vs festive: +3.625 (p 3.2e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.663 (p 6.3e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.549 (p 2e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.298 (p 1.2e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.160 (p 1.1e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.620 (p 1.1e-48)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.381 (p 0.057)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.278 (p 0.26)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.035 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.082)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.35)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.57)

### all / x_sf2_ff15_st02_s0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 6.744 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.335 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.322 (p 0.018)
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 2.7e-07)
* secondary, significantly worse: longest stall s vs bola: +0.347 (p 0.00023)
* secondary, significantly worse: longest stall s vs festive: +0.515 (p 0.0012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.926 (p 3.2e-109)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.503 (p 0.003)
* secondary, significantly worse: switches vs hlsjs: +8.542 (p 3.2e-134)
* secondary, significantly worse: switches vs festive: +7.366 (p 2.8e-139)
* secondary, significantly worse: switches vs robustmpc: +3.618 (p 1.5e-83)
* secondary, significantly worse: switches vs pensieve_v12: +2.261 (p 2.9e-44)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.002 (p 2.6e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.217 (p 1.2e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.452 (p 9.9e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.540 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 2.8e-101)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.210 (p 6.4e-83)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.195 (p 7e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.410 (p 8.5e-85)
* secondary, significantly worse: oscillations vs hlsjs: +3.859 (p 3.2e-124)
* secondary, significantly worse: oscillations vs festive: +3.770 (p 3.5e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.809 (p 2.9e-100)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.695 (p 1e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.444 (p 3.5e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.180 (p 5e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.641 (p 2.4e-50)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.155 (p 0.099)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.051 (p 0.34)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.025 (p 0.33)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.083)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.35)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.41)

### all / x_sf2_ff2_st02: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.346 vs best competitor 11.464
* scenario belgium_4g:train: 6.666 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.143 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.523 (p 0.016)
* secondary, significantly worse: sessions with a stall vs festive: +0.072 (p 9.9e-07)
* secondary, significantly worse: longest stall s vs bola: +0.405 (p 0.00026)
* secondary, significantly worse: longest stall s vs festive: +0.574 (p 0.0015)
* secondary, significantly worse: switches vs dashjs_throughput: +3.835 (p 3.7e-110)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.412 (p 0.012)
* secondary, significantly worse: switches vs hlsjs: +8.451 (p 1e-134)
* secondary, significantly worse: switches vs festive: +7.275 (p 2e-139)
* secondary, significantly worse: switches vs robustmpc: +3.527 (p 1.1e-84)
* secondary, significantly worse: switches vs pensieve_v12: +2.170 (p 1.3e-42)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.911 (p 2.1e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.218 (p 4.5e-111)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.454 (p 1.9e-134)
* secondary, significantly worse: smoothness penalty vs festive: +0.542 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.229 (p 9.7e-106)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.211 (p 8.6e-85)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.197 (p 5.9e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.324 (p 3.8e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.774 (p 2.9e-126)
* secondary, significantly worse: oscillations vs festive: +3.685 (p 6.6e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.724 (p 6.7e-101)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.610 (p 4.8e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.358 (p 5.4e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.168 (p 1.1e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.629 (p 7.8e-51)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.356 (p 0.093)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.252 (p 0.32)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.035 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.009 (p 0.54)

### all / x_sf2_st02: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.223 vs best competitor 11.464
* scenario belgium_4g:train: 6.666 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.143 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.522 (p 0.018)
* secondary, significantly worse: sessions with a stall vs festive: +0.069 (p 1.9e-06)
* secondary, significantly worse: longest stall s vs bola: +0.404 (p 0.00033)
* secondary, significantly worse: longest stall s vs festive: +0.573 (p 0.0013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.916 (p 5.4e-112)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.493 (p 0.0038)
* secondary, significantly worse: switches vs hlsjs: +8.531 (p 9.5e-137)
* secondary, significantly worse: switches vs festive: +7.356 (p 5e-140)
* secondary, significantly worse: switches vs robustmpc: +3.608 (p 1.2e-88)
* secondary, significantly worse: switches vs pensieve_v12: +2.250 (p 1.9e-45)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.992 (p 5.8e-37)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.228 (p 2.2e-112)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.463 (p 9.5e-137)
* secondary, significantly worse: smoothness penalty vs festive: +0.552 (p 5.3e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.239 (p 5.4e-112)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.221 (p 1.9e-89)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.207 (p 1.3e-72)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.364 (p 4.1e-86)
* secondary, significantly worse: oscillations vs hlsjs: +3.813 (p 1.6e-128)
* secondary, significantly worse: oscillations vs festive: +3.725 (p 3.8e-128)
* secondary, significantly worse: oscillations vs robustmpc: +2.763 (p 3.6e-103)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.650 (p 4.4e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.398 (p 7.9e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.185 (p 1.2e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.645 (p 4.2e-54)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.355 (p 0.1)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.251 (p 0.33)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.033 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.015 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.007 (p 0.66)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| s1_ff15 | 3.967 | 11.040 | 5.366 | 1.330 | 9/10 | 4 | 25 | 5 |
| x_sf2_ff15 | 3.964 | 11.062 | 5.367 | 1.317 | 9/10 | 2 | 27 | 4 |
| x_sf2_ff15_st02 | 3.949 | 11.076 | 5.348 | 1.304 | 9/10 | 1 | 28 | 3 |
| x_sf2_ff1_st02 | 3.990 | 11.191 | 5.392 | 1.334 | 9/10 | 1 | 33 | 2 |
| x_sf25_ff15_st02 | 3.942 | 11.076 | 5.336 | 1.304 | 9/10 | 1 | 30 | 1 |
| x_sf2_ff15_st02_fas | 3.953 | 11.072 | 5.354 | 1.307 | 9/10 | 2 | 27 | 4 |
| x_sf2_ff15_st02_s0 | 4.026 | 11.053 | 5.415 | 1.406 | 9/10 | 3 | 27 | 4 |
| x_sf2_ff2_st02 | 3.948 | 11.014 | 5.333 | 1.329 | 9/10 | 3 | 28 | 4 |
| x_sf2_st02 | 3.931 | 11.014 | 5.320 | 1.305 | 9/10 | 3 | 28 | 3 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | s1_ff15 | x_sf2_ff15 | x_sf2_ff15_st02 | x_sf2_ff1_st02 | x_sf25_ff15_st02 | x_sf2_ff15_st02_fas | x_sf2_ff15_st02_s0 | x_sf2_ff2_st02 | x_sf2_st02 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.487 | 4.525 | 4.619 | 4.832 | 4.673 | 4.591 | 4.248 | 4.553 | 4.557 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.592 | 0.612 | 0.632 | 0.681 | 0.649 | 0.625 | 0.614 | 0.625 | 0.624 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.293 | 0.300 | 0.312 | 0.346 | 0.319 | 0.312 | 0.312 | 0.307 | 0.305 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.592 | 3.579 | 3.642 | 3.822 | 3.656 | 3.661 | 3.488 | 3.583 | 3.588 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 11.003 | 10.832 | 11.108 | 10.829 | 11.193 | 11.080 | 11.349 | 11.183 | 11.217 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.686 | 0.679 | 0.687 | 0.662 | 0.694 | 0.686 | 0.697 | 0.695 | 0.700 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.780 | 3.647 | 3.859 | 3.759 | 3.908 | 3.836 | 4.019 | 3.897 | 3.920 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.614 | 6.616 | 6.640 | 6.726 | 6.658 | 6.634 | 6.605 | 6.625 | 6.615 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.042 | 3.040 | 3.046 | 3.037 | 3.053 | 3.044 | 3.040 | 3.048 | 3.049 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -0.200 | -0.230 | -0.310 | -0.417 | -0.355 | -0.287 | 0.024 | -0.266 | -0.285 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.281 | 2.285 | 2.289 | 2.289 | 2.291 | 2.287 | 2.293 | 2.291 | 2.289 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.282 | 3.285 | 3.262 | 3.328 | 3.248 | 3.267 | 3.329 | 3.253 | 3.231 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.911 | 1.927 | 1.888 | 2.003 | 1.860 | 1.895 | 1.936 | 1.863 | 1.832 |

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

### irish4g / s1_ff15: failed checks

* mean easy vs bba0: tie (+0.411, p 0.061)
* per-session easy vs bba0: won 19/26, median +0.301, p 0.066
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.595 (p 0.0054)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.675 (p 0.0054)
* secondary, significantly worse: sessions with a stall vs festive: +0.098 (p 6.8e-08)
* secondary, significantly worse: longest stall s vs bola: +0.662 (p 1.9e-05)
* secondary, significantly worse: longest stall s vs festive: +0.818 (p 8.2e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.488 (p 2.5e-73)
* secondary, significantly worse: switches vs hlsjs: +8.725 (p 4.7e-92)
* secondary, significantly worse: switches vs festive: +7.598 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.341 (p 3.7e-56)
* secondary, significantly worse: switches vs pensieve_v12: +2.237 (p 1.1e-30)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.632 (p 3.2e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.240 (p 3.3e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.533 (p 2e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.631 (p 7.2e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.255 (p 2.1e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.259 (p 2.2e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.273 (p 7e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.076 (p 9.9e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.661 (p 2e-86)
* secondary, significantly worse: oscillations vs festive: +3.590 (p 2.7e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.593 (p 1e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.714 (p 3e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.798 (p 4.6e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 2.7e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.735 (p 2.1e-35)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.497 (p 0.074)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.025 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.024 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.57)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.067)

### irish4g / x_sf2_ff15: failed checks

* per-session easy vs bba0: won 20/26, median +0.350, p 0.058
* scenario ireland_4g:train_B: -0.136 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.633 (p 0.011)
* secondary, significantly worse: rebuffer s vs festive: +0.536 (p 0.038)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.713 (p 0.0063)
* secondary, significantly worse: sessions with a stall vs bola: +0.031 (p 0.046)
* secondary, significantly worse: sessions with a stall vs festive: +0.105 (p 1.4e-08)
* secondary, significantly worse: longest stall s vs bola: +0.650 (p 8.2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.805 (p 0.00011)
* secondary, significantly worse: switches vs dashjs_throughput: +3.317 (p 3e-70)
* secondary, significantly worse: switches vs hlsjs: +8.554 (p 6.2e-92)
* secondary, significantly worse: switches vs festive: +7.427 (p 2.5e-94)
* secondary, significantly worse: switches vs robustmpc: +3.169 (p 1.9e-52)
* secondary, significantly worse: switches vs pensieve_v12: +2.066 (p 6.7e-28)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.461 (p 2.3e-38)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.233 (p 7.5e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.527 (p 6.2e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.624 (p 1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.248 (p 2.5e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.252 (p 6.2e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.266 (p 8.3e-66)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.944 (p 1.1e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.529 (p 1.7e-84)
* secondary, significantly worse: oscillations vs festive: +3.458 (p 5.7e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.461 (p 1.6e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.581 (p 5.3e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.666 (p 6.1e-10)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.211 (p 1.1e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.732 (p 5.9e-35)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.046 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.33)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.062)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.000 (p 0.6)

### irish4g / x_sf2_ff15_st02: failed checks

* scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.726 (p 0.00054)
* secondary, significantly worse: rebuffer s vs festive: +0.629 (p 0.0031)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.806 (p 0.00028)
* secondary, significantly worse: stall events vs robustmpc: +0.066 (p 0.033)
* secondary, significantly worse: sessions with a stall vs bola: +0.042 (p 0.0061)
* secondary, significantly worse: sessions with a stall vs festive: +0.117 (p 2.3e-10)
* secondary, significantly worse: longest stall s vs bola: +0.712 (p 2.3e-06)
* secondary, significantly worse: longest stall s vs festive: +0.868 (p 1.4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.593 (p 2.3e-72)
* secondary, significantly worse: switches vs hlsjs: +8.831 (p 4.6e-92)
* secondary, significantly worse: switches vs festive: +7.703 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.446 (p 1.9e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.342 (p 3.5e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.737 (p 5e-45)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.241 (p 1.5e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.535 (p 4.6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.632 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.256 (p 2.2e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.260 (p 5e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.274 (p 1.2e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.156 (p 3e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.741 (p 1.3e-85)
* secondary, significantly worse: oscillations vs festive: +3.669 (p 1.1e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.673 (p 1.6e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.793 (p 6e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.878 (p 1.5e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.188 (p 5.6e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.709 (p 7.2e-34)
* secondary, worse mean (n.s.): stall events vs bola: +0.008 (p 0.52)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.029 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.33)

### irish4g / x_sf2_ff1_st02: failed checks

* scenario ireland_4g:train_B: -0.284 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.940 (p 4.5e-07)
* secondary, significantly worse: rebuffer s vs festive: +0.843 (p 3.2e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.020 (p 7.9e-08)
* secondary, significantly worse: stall events vs bola: +0.058 (p 0.017)
* secondary, significantly worse: stall events vs festive: +0.008 (p 0.038)
* secondary, significantly worse: stall events vs robustmpc: +0.115 (p 0.0002)
* secondary, significantly worse: sessions with a stall vs bola: +0.076 (p 5.7e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.151 (p 2.6e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.063 (p 0.00063)
* secondary, significantly worse: longest stall s vs bola: +0.892 (p 5.1e-10)
* secondary, significantly worse: longest stall s vs festive: +1.048 (p 8.3e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.142 (p 9.5e-16)
* secondary, significantly worse: switches vs dashjs_throughput: +3.314 (p 5e-65)
* secondary, significantly worse: switches vs hlsjs: +8.551 (p 7.3e-91)
* secondary, significantly worse: switches vs festive: +7.424 (p 1.9e-94)
* secondary, significantly worse: switches vs robustmpc: +3.166 (p 2.3e-47)
* secondary, significantly worse: switches vs pensieve_v12: +2.063 (p 7.6e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.458 (p 1.6e-38)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.217 (p 6.6e-66)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.510 (p 3.7e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.608 (p 4.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.232 (p 1.4e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.235 (p 1.5e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.249 (p 5.7e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.056 (p 1.9e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.641 (p 1.1e-84)
* secondary, significantly worse: oscillations vs festive: +3.569 (p 1.3e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.573 (p 9.5e-66)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.693 (p 1.2e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.778 (p 1.4e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.101 (p 2.1e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.623 (p 9.2e-26)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.014 (p 0.043)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.020 (p 0.23)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.003 (p 0.51)

### irish4g / x_sf25_ff15_st02: failed checks

* scenario ireland_4g:train_B: -0.118 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.781 (p 5.5e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.684 (p 0.00054)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.861 (p 2.8e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.083 (p 0.006)
* secondary, significantly worse: sessions with a stall vs bola: +0.049 (p 0.0019)
* secondary, significantly worse: sessions with a stall vs festive: +0.124 (p 4.3e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.036 (p 0.044)
* secondary, significantly worse: longest stall s vs bola: +0.727 (p 1.2e-06)
* secondary, significantly worse: longest stall s vs festive: +0.882 (p 7.6e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.678 (p 9.7e-72)
* secondary, significantly worse: switches vs hlsjs: +8.915 (p 6.7e-92)
* secondary, significantly worse: switches vs festive: +7.788 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.531 (p 3.1e-56)
* secondary, significantly worse: switches vs pensieve_v12: +2.427 (p 6.1e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.822 (p 6.2e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.249 (p 1.1e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.542 (p 4.3e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.639 (p 3.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.263 (p 2.1e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.267 (p 8.3e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.281 (p 9e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.205 (p 3.7e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.790 (p 9.8e-86)
* secondary, significantly worse: oscillations vs festive: +3.719 (p 4.7e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.722 (p 9.8e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.842 (p 4.5e-14)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.927 (p 1.2e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.169 (p 5.6e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.691 (p 4.3e-33)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.008 (p 0.003)
* secondary, worse mean (n.s.): stall events vs bola: +0.025 (p 0.2)

### irish4g / x_sf2_ff15_st02_fas: failed checks

* per-session easy vs bba0: won 19/26, median +0.362, p 0.055
* scenario ireland_4g:train_B: -0.140 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.699 (p 0.00068)
* secondary, significantly worse: rebuffer s vs festive: +0.602 (p 0.0066)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.779 (p 0.0004)
* secondary, significantly worse: sessions with a stall vs bola: +0.042 (p 0.0062)
* secondary, significantly worse: sessions with a stall vs festive: +0.117 (p 2.3e-10)
* secondary, significantly worse: longest stall s vs bola: +0.731 (p 2.4e-06)
* secondary, significantly worse: longest stall s vs festive: +0.887 (p 7.1e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.564 (p 1.3e-72)
* secondary, significantly worse: switches vs hlsjs: +8.802 (p 4.6e-92)
* secondary, significantly worse: switches vs festive: +7.675 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.417 (p 2.1e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.314 (p 3.4e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.708 (p 3.1e-44)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.240 (p 3.5e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.534 (p 4.6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.631 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.255 (p 2.4e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.259 (p 8.8e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.273 (p 2.9e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.132 (p 1.5e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.717 (p 1.3e-85)
* secondary, significantly worse: oscillations vs festive: +3.646 (p 1.1e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.649 (p 3e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.769 (p 1.8e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.854 (p 9.4e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.193 (p 8e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.715 (p 4.2e-34)
* secondary, worse mean (n.s.): stall events vs bola: +0.002 (p 0.7)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.059 (p 0.052)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.029 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.21)

### irish4g / x_sf2_ff15_st02_s0: failed checks

* mean easy vs bba0: tie (+0.424, p 0.057)
* per-session easy vs bba0: won 19/26, median +0.362, p 0.091
* scenario ireland_4g:train_B: 0.335 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.356 (p 0.0018)
* secondary, significantly worse: rebuffer s vs festive: +0.258 (p 0.011)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.435 (p 0.0023)
* secondary, significantly worse: sessions with a stall vs bola: +0.042 (p 0.0062)
* secondary, significantly worse: sessions with a stall vs festive: +0.117 (p 2.4e-10)
* secondary, significantly worse: longest stall s vs bola: +0.558 (p 7.7e-06)
* secondary, significantly worse: longest stall s vs festive: +0.714 (p 3.1e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.834 (p 8.7e-75)
* secondary, significantly worse: switches vs hlsjs: +9.071 (p 4.7e-92)
* secondary, significantly worse: switches vs festive: +7.944 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.686 (p 2.7e-58)
* secondary, significantly worse: switches vs pensieve_v12: +2.583 (p 5.1e-37)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.978 (p 2.7e-48)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.251 (p 4e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.544 (p 4.7e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.642 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.266 (p 2.4e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.270 (p 2.1e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.284 (p 1.1e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.315 (p 2.5e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.900 (p 1.4e-85)
* secondary, significantly worse: oscillations vs festive: +3.829 (p 1.2e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.832 (p 1.3e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.953 (p 6.1e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.037 (p 2.1e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.222 (p 7.9e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.743 (p 1.2e-35)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.047 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.029 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.14)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.000 (p 1)

### irish4g / x_sf2_ff2_st02: failed checks

* mean easy vs bba0: tie (+0.386, p 0.066)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.075
* scenario ireland_4g:train_B: -0.143 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.661 (p 0.0015)
* secondary, significantly worse: rebuffer s vs festive: +0.564 (p 0.0092)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.741 (p 0.002)
* secondary, significantly worse: sessions with a stall vs bola: +0.037 (p 0.014)
* secondary, significantly worse: sessions with a stall vs festive: +0.112 (p 8.2e-10)
* secondary, significantly worse: longest stall s vs bola: +0.654 (p 9.9e-06)
* secondary, significantly worse: longest stall s vs festive: +0.810 (p 4.1e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.668 (p 9.5e-75)
* secondary, significantly worse: switches vs hlsjs: +8.905 (p 2.3e-92)
* secondary, significantly worse: switches vs festive: +7.778 (p 1.4e-94)
* secondary, significantly worse: switches vs robustmpc: +3.520 (p 3.8e-58)
* secondary, significantly worse: switches vs pensieve_v12: +2.417 (p 7.8e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.812 (p 6.9e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.249 (p 2.1e-76)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.543 (p 9.1e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.640 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.264 (p 2.5e-76)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.268 (p 5.6e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.282 (p 3.7e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.193 (p 1.2e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.778 (p 3.7e-87)
* secondary, significantly worse: oscillations vs festive: +3.707 (p 5.6e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.710 (p 6.5e-70)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.831 (p 4.5e-14)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.915 (p 1.4e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.202 (p 7.3e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.723 (p 1.7e-35)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.004 (p 0.0027)
* secondary, worse mean (n.s.): stall events vs bola: +0.002 (p 0.7)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.059 (p 0.058)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.18)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.36)

### irish4g / x_sf2_st02: failed checks

* mean easy vs bba0: tie (+0.386, p 0.066)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.075
* scenario ireland_4g:train_B: -0.143 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.665 (p 0.0013)
* secondary, significantly worse: rebuffer s vs festive: +0.567 (p 0.0096)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.745 (p 0.0017)
* secondary, significantly worse: sessions with a stall vs bola: +0.036 (p 0.019)
* secondary, significantly worse: sessions with a stall vs festive: +0.110 (p 1.2e-09)
* secondary, significantly worse: longest stall s vs bola: +0.658 (p 8.4e-06)
* secondary, significantly worse: longest stall s vs festive: +0.814 (p 3.5e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.702 (p 4.2e-75)
* secondary, significantly worse: switches vs hlsjs: +8.939 (p 5.1e-93)
* secondary, significantly worse: switches vs festive: +7.812 (p 9.2e-95)
* secondary, significantly worse: switches vs robustmpc: +3.554 (p 2.2e-59)
* secondary, significantly worse: switches vs pensieve_v12: +2.451 (p 1.5e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.846 (p 1.1e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.254 (p 4.1e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.548 (p 2.9e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.645 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.269 (p 2.5e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.273 (p 8.6e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.287 (p 5.5e-71)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.217 (p 2.3e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.802 (p 1.5e-87)
* secondary, significantly worse: oscillations vs festive: +3.731 (p 2.2e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.734 (p 2.4e-70)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.854 (p 1.2e-14)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.939 (p 3.1e-16)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.212 (p 2e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.734 (p 2.2e-36)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.036 (p 0.012)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.058 (p 0.067)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.022 (p 0.21)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.45)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| s1_ff15 | 3.119 | 14.241 | 3.638 | 0.801 | 9/14 | 12 | 17 | 4 |
| x_sf2_ff15 | 3.138 | 14.308 | 3.657 | 0.817 | 9/14 | 10 | 17 | 2 |
| x_sf2_ff15_st02 | 3.133 | 14.308 | 3.643 | 0.826 | 11/14 | 7 | 18 | 8 |
| x_sf2_ff1_st02 | 3.209 | 14.315 | 3.732 | 0.887 | 11/14 | 6 | 17 | 9 |
| x_sf25_ff15_st02 | 3.148 | 14.311 | 3.656 | 0.849 | 11/14 | 7 | 17 | 10 |
| x_sf2_ff15_st02_fas | 3.124 | 14.308 | 3.637 | 0.811 | 11/14 | 7 | 18 | 8 |
| x_sf2_ff15_st02_s0 | 3.113 | 14.308 | 3.632 | 0.786 | 12/14 | 6 | 18 | 9 |
| x_sf2_ff2_st02 | 3.104 | 14.241 | 3.613 | 0.804 | 11/14 | 7 | 18 | 9 |
| x_sf2_st02 | 3.058 | 14.152 | 3.563 | 0.770 | 11/14 | 15 | 19 | 8 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | s1_ff15 | x_sf2_ff15 | x_sf2_ff15_st02 | x_sf2_ff1_st02 | x_sf25_ff15_st02 | x_sf2_ff15_st02_fas | x_sf2_ff15_st02_s0 | x_sf2_ff2_st02 | x_sf2_st02 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 2.888 | 2.960 | 3.057 | 3.035 | 3.043 | 3.050 | 3.063 | 3.051 | 3.040 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.561 | 0.574 | 0.661 | 0.685 | 0.661 | 0.654 | 0.647 | 0.654 | 0.651 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.221 | 0.235 | 0.280 | 0.291 | 0.277 | 0.280 | 0.280 | 0.277 | 0.273 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.307 | 3.359 | 3.362 | 3.271 | 3.350 | 3.362 | 3.379 | 3.360 | 3.349 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.211 | 8.962 | 9.630 | 9.363 | 9.682 | 9.585 | 9.654 | 9.716 | 9.893 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.370 | 0.353 | 0.371 | 0.341 | 0.375 | 0.369 | 0.372 | 0.381 | 0.401 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.512 | 3.394 | 3.841 | 3.689 | 3.792 | 3.803 | 3.872 | 3.862 | 3.934 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.078 | 5.103 | 5.147 | 5.187 | 5.162 | 5.135 | 5.131 | 5.127 | 5.097 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.631 | 2.633 | 2.635 | 2.636 | 2.641 | 2.633 | 2.631 | 2.633 | 2.633 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.257 | -0.287 | -0.361 | -0.269 | -0.335 | -0.365 | -0.385 | -0.385 | -0.424 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.595 | 1.599 | 1.619 | 1.627 | 1.625 | 1.614 | 1.614 | 1.616 | 1.612 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.748 | 2.785 | 2.762 | 2.869 | 2.774 | 2.755 | 2.741 | 2.723 | 2.657 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.007 | 2.080 | 2.021 | 2.187 | 2.025 | 2.016 | 1.997 | 1.962 | 1.856 |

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

### v3pool / s1_ff15: failed checks

* mean easy vs hlsjs: tie (+1.366, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.213, p 0.21)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:train: -1.408 vs best competitor -1.244
* scenario norway_3g:metro: -5.907 vs best competitor -5.879
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* scenario belgium_4g:train: 6.815 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.671 (p 8e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.090 (p 0.00057)
* secondary, significantly worse: switches vs hlsjs: +7.017 (p 4.3e-43)
* secondary, significantly worse: switches vs festive: +5.744 (p 7.5e-45)
* secondary, significantly worse: switches vs robustmpc: +3.035 (p 1.5e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.159 (p 4.8e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 2.5e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.261 (p 1e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.331 (p 5.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 1e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.085 (p 1.7e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.242 (p 1.9e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.415 (p 8.6e-41)
* secondary, significantly worse: oscillations vs festive: +3.291 (p 1e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.401 (p 1.5e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.148 (p 1.4e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.484 (p 3e-22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.039 (p 0.33)
* secondary, worse mean (n.s.): switches vs bola: +0.176 (p 0.37)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_ctrl13: +0.012 (p 0.51)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.128 (p 0.27)

### v3pool / x_sf2_ff15: failed checks

* mean easy vs hlsjs: tie (+1.433, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:train: -1.408 vs best competitor -1.244
* scenario norway_3g:metro: -5.907 vs best competitor -5.879
* scenario norway_3g:car: 0.519 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.422 (p 4.3e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.841 (p 0.0044)
* secondary, significantly worse: switches vs hlsjs: +6.768 (p 5.1e-42)
* secondary, significantly worse: switches vs festive: +5.495 (p 5.8e-44)
* secondary, significantly worse: switches vs robustmpc: +2.785 (p 4.5e-22)
* secondary, significantly worse: switches vs pensieve_v12: +0.910 (p 0.00038)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.127 (p 7.8e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.244 (p 5.9e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.314 (p 3.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.131 (p 6.2e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.068 (p 7.7e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.125 (p 8.6e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.298 (p 3.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.173 (p 6.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.284 (p 3.4e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.122 (p 2.2e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.458 (p 6.8e-20)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.091 (p 0.7)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.010 (p 0.42)

### v3pool / x_sf2_ff15_st02: failed checks

* mean easy vs hlsjs: tie (+1.433, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.090 (p 1.2e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.509 (p 5.8e-05)
* secondary, significantly worse: switches vs hlsjs: +7.436 (p 2.3e-42)
* secondary, significantly worse: switches vs festive: +6.163 (p 1.5e-44)
* secondary, significantly worse: switches vs robustmpc: +3.453 (p 1.4e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.578 (p 7.5e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 5.8e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.261 (p 4.1e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.331 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 4.5e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.085 (p 4.8e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.013 (p 0.0012)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.571 (p 1.7e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.457 (p 0.039)
* secondary, significantly worse: oscillations vs hlsjs: +3.744 (p 9.2e-40)
* secondary, significantly worse: oscillations vs festive: +3.619 (p 1.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.730 (p 8.4e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.415 (p 1.5e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.085 (p 0.85)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.094 (p 0.79)
* secondary, worse mean (n.s.): switches vs bola: +0.595 (p 0.079)
* secondary, worse mean (n.s.): oscillations vs bola: +0.270 (p 0.13)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.138 (p 0.3)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.079 (p 1)

### v3pool / x_sf2_ff1_st02: failed checks

* mean easy vs hlsjs: tie (+1.440, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.288, p 0.14)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* scenario belgium_4g:train: 7.427 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.052 (p 0.043)
* secondary, significantly worse: switches vs dashjs_throughput: +3.824 (p 3.2e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.242 (p 0.00094)
* secondary, significantly worse: switches vs hlsjs: +7.170 (p 2.5e-41)
* secondary, significantly worse: switches vs festive: +5.896 (p 6.6e-44)
* secondary, significantly worse: switches vs robustmpc: +3.187 (p 1e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.311 (p 7.9e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.115 (p 5.5e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.232 (p 3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.302 (p 8.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.118 (p 4.7e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.055 (p 2.8e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.419 (p 1.1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.592 (p 2.1e-38)
* secondary, significantly worse: oscillations vs festive: +3.467 (p 2.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.578 (p 2.3e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.375 (p 3e-17)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.063 (p 0.75)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.017 (p 0.77)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.93)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.021 (p 0.43)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.003 (p 0.57)
* secondary, worse mean (n.s.): switches vs bola: +0.329 (p 0.24)
* secondary, worse mean (n.s.): oscillations vs bola: +0.118 (p 0.23)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.304 (p 0.1)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.039 (p 0.65)

### v3pool / x_sf25_ff15_st02: failed checks

* mean easy vs hlsjs: tie (+1.436, p 0.055)
* mean easy vs pensieve_ctrl13: tie (+0.283, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.142 (p 6.1e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.561 (p 3.6e-05)
* secondary, significantly worse: switches vs hlsjs: +7.488 (p 2.4e-42)
* secondary, significantly worse: switches vs festive: +6.215 (p 1.7e-44)
* secondary, significantly worse: switches vs robustmpc: +3.505 (p 4.9e-27)
* secondary, significantly worse: switches vs pensieve_v12: +1.630 (p 3.6e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.149 (p 5.5e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.265 (p 3.9e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.336 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.152 (p 3.8e-30)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.089 (p 8.6e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.017 (p 0.00041)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.522 (p 1.1e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.696 (p 1.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.571 (p 1.9e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.682 (p 5.1e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.400 (p 3.2e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.070 (p 0.7)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.038 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.007 (p 0.81)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.082 (p 0.69)
* secondary, worse mean (n.s.): switches vs bola: +0.647 (p 0.057)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.038 (p 0.49)
* secondary, worse mean (n.s.): oscillations vs bola: +0.221 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.408 (p 0.062)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.090 (p 0.47)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.064 (p 0.54)

### v3pool / x_sf2_ff15_st02_fas: failed checks

* mean easy vs hlsjs: tie (+1.433, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.506 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.366 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.045 (p 7.1e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.464 (p 6.9e-05)
* secondary, significantly worse: switches vs hlsjs: +7.391 (p 2.7e-42)
* secondary, significantly worse: switches vs festive: +6.118 (p 1.5e-44)
* secondary, significantly worse: switches vs robustmpc: +3.408 (p 1.4e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.533 (p 1.3e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.144 (p 5.3e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.260 (p 4.5e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.330 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.147 (p 4.4e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.084 (p 1e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.012 (p 0.0033)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.533 (p 1.4e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.419 (p 0.049)
* secondary, significantly worse: oscillations vs hlsjs: +3.706 (p 9.2e-40)
* secondary, significantly worse: oscillations vs festive: +3.581 (p 1.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.692 (p 6.3e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.427 (p 8.4e-19)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.078 (p 0.81)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.094 (p 0.78)
* secondary, worse mean (n.s.): switches vs bola: +0.550 (p 0.085)
* secondary, worse mean (n.s.): oscillations vs bola: +0.232 (p 0.15)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.100 (p 0.33)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.091 (p 0.59)

### v3pool / x_sf2_ff15_st02_s0: failed checks

* mean easy vs hlsjs: tie (+1.433, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 6.744 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.114 (p 9.8e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.533 (p 3.7e-05)
* secondary, significantly worse: switches vs hlsjs: +7.460 (p 2.5e-42)
* secondary, significantly worse: switches vs festive: +6.187 (p 1.6e-44)
* secondary, significantly worse: switches vs robustmpc: +3.478 (p 1.2e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.602 (p 3.9e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.146 (p 6.3e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.263 (p 4.1e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.333 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.150 (p 4.4e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.087 (p 6.9e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.014 (p 0.00083)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.602 (p 7.4e-31)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.488 (p 0.031)
* secondary, significantly worse: oscillations vs hlsjs: +3.775 (p 9.2e-40)
* secondary, significantly worse: oscillations vs festive: +3.651 (p 1.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.761 (p 6.8e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.431 (p 7.8e-19)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.091 (p 0.84)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.72)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.111 (p 0.72)
* secondary, worse mean (n.s.): switches vs bola: +0.619 (p 0.067)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.010 (p 0.53)
* secondary, worse mean (n.s.): oscillations vs bola: +0.301 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.170 (p 0.2)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.095 (p 0.69)

### v3pool / x_sf2_ff2_st02: failed checks

* mean easy vs hlsjs: tie (+1.366, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.213, p 0.21)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.346 vs best competitor 11.464
* scenario belgium_4g:train: 6.666 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.176 (p 1e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.595 (p 2.6e-05)
* secondary, significantly worse: switches vs hlsjs: +7.522 (p 1.3e-42)
* secondary, significantly worse: switches vs festive: +6.249 (p 1.2e-44)
* secondary, significantly worse: switches vs robustmpc: +3.540 (p 6.9e-28)
* secondary, significantly worse: switches vs pensieve_v12: +1.664 (p 1.5e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.155 (p 1e-39)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.272 (p 9.5e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.342 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.158 (p 3.1e-31)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.096 (p 8.7e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.023 (p 0.00011)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.592 (p 8.3e-31)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.478 (p 0.038)
* secondary, significantly worse: oscillations vs hlsjs: +3.765 (p 3e-40)
* secondary, significantly worse: oscillations vs festive: +3.640 (p 4.2e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.751 (p 2.8e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.435 (p 1.2e-19)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.079 (p 0.79)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.038 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.007 (p 0.82)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.092 (p 0.76)
* secondary, worse mean (n.s.): switches vs bola: +0.682 (p 0.055)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.073 (p 0.44)
* secondary, worse mean (n.s.): oscillations vs bola: +0.291 (p 0.13)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.159 (p 0.23)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.099 (p 0.57)

### v3pool / x_sf2_st02: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.13
* mean easy vs bba0: tie (+0.583, p 0.067)
* per-session easy vs bba0: won 9/11, median +0.265, p 0.088
* mean easy vs hlsjs: tie (+1.277, p 0.077)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.11
* mean easy vs pensieve_v12: tie (+0.147, p 0.14)
* per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.13
* mean easy vs pensieve_ctrl13: tie (+0.124, p 0.48)
* per-session easy vs pensieve_ctrl13: won 8/11, median +0.173, p 0.27
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.223 vs best competitor 11.464
* scenario belgium_4g:train: 6.666 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.353 (p 4.4e-38)
* secondary, significantly worse: switches vs bola: +0.858 (p 0.021)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.772 (p 2.6e-06)
* secondary, significantly worse: switches vs hlsjs: +7.699 (p 9.2e-44)
* secondary, significantly worse: switches vs festive: +6.426 (p 2.6e-45)
* secondary, significantly worse: switches vs robustmpc: +3.716 (p 1.8e-30)
* secondary, significantly worse: switches vs pensieve_v12: +1.841 (p 2.2e-11)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.175 (p 4.8e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.292 (p 2.3e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.362 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.178 (p 1.6e-35)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.115 (p 5.2e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.043 (p 7.4e-06)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.664 (p 4.3e-32)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.550 (p 0.021)
* secondary, significantly worse: oscillations vs hlsjs: +3.837 (p 7.9e-42)
* secondary, significantly worse: oscillations vs festive: +3.713 (p 1.1e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.824 (p 4.9e-34)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.465 (p 2.5e-23)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.068 (p 0.7)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.035 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.003 (p 0.93)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.081 (p 0.75)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.249 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs bola: +0.363 (p 0.077)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.232 (p 0.12)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.129 (p 0.41)
