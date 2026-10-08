# v4 development run v4_d20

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
| fq10 | 11.869 | 4.534 | 1.001 | 3.496 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| ow05_ff12 | 12.121 | 4.823 | **1.213** | 3.755 |
| fq05 | 11.573 | 4.425 | 0.886 | 3.377 |
| fq20 | 12.019 | 4.650 | 1.133 | 3.620 |
| fq05_m2 | 11.439 | 4.315 | 0.863 | 3.299 |
| fq10_m2 | 11.824 | 4.453 | 0.909 | 3.413 |
| fq20_m2 | 11.982 | 4.600 | 1.058 | 3.561 |
| E_fq10 | 12.254 | 4.651 | 1.040 | 3.595 |
| E_fq20 | 12.421 | 4.776 | 0.961 | 3.644 |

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
| fq10 | 14.468 | 13.757 | 11.791 | 11.589 | 0.485 | -1.421 | 5.190 | -1.975 | -5.848 | 0.672 | 11.289 | 12.855 | 7.169 | -0.923 | 14.761 | 9.192 | 6.253 | 8.504 | 3.939 | 2.022 | 2.007 | 1.215 | 3.231 | -5.555 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| ow05_ff12 | 14.468 | 14.214 | 11.704 | 12.054 | 0.499 | -1.409 | 5.988 | -1.946 | -5.858 | 0.672 | 11.752 | 12.978 | 7.359 | -0.911 | 14.761 | 9.585 | 7.056 | 9.015 | 4.255 | 2.829 | 2.027 | 1.329 | 3.271 | -5.090 |
| fq05 | 14.468 | 12.819 | 11.053 | 11.274 | 0.512 | -1.424 | 4.698 | -1.965 | -6.078 | 0.666 | 10.744 | 12.443 | 6.733 | -0.925 | 14.761 | 8.844 | 6.205 | 8.297 | 3.883 | 1.988 | 1.979 | 1.129 | 3.173 | -5.722 |
| fq20 | 14.468 | 14.190 | 11.704 | 11.779 | 0.496 | -1.409 | 5.656 | -1.965 | -5.817 | 0.672 | 11.348 | 12.978 | 7.359 | -0.916 | 14.761 | 9.380 | 6.627 | 8.721 | 4.055 | 2.309 | 2.022 | 1.195 | 3.338 | -5.352 |
| fq05_m2 | 14.468 | 12.214 | 10.581 | 10.936 | 0.512 | -1.438 | 4.269 | -1.989 | -5.951 | 0.656 | 10.775 | 11.899 | 7.207 | -0.909 | 14.761 | 8.737 | 6.033 | 8.184 | 3.761 | 1.774 | 1.959 | 1.141 | 3.123 | -5.314 |
| fq10_m2 | 14.468 | 13.578 | 11.179 | 11.445 | 0.509 | -1.428 | 4.861 | -1.958 | -6.084 | 0.656 | 10.911 | 12.565 | 6.624 | -0.919 | 14.761 | 9.150 | 6.093 | 8.361 | 3.887 | 1.732 | 1.963 | 1.221 | 3.180 | -5.616 |
| fq20_m2 | 14.468 | 14.100 | 11.654 | 11.716 | 0.485 | -1.412 | 5.388 | -1.974 | -5.842 | 0.656 | 11.416 | 12.910 | 7.278 | -0.921 | 14.761 | 9.331 | 6.549 | 8.645 | 3.993 | 2.138 | 1.994 | 1.049 | 3.305 | -5.443 |
| E_fq10 | 14.512 | 13.794 | 11.671 | 11.645 | 0.577 | -1.520 | 5.399 | -1.927 | -6.269 | 0.668 | 11.413 | 12.440 | 8.109 | -0.922 | 14.822 | 9.931 | 6.668 | 8.900 | 4.021 | 1.825 | 2.046 | 1.254 | 3.551 | -6.122 |
| E_fq20 | 14.594 | 14.251 | 11.908 | 11.922 | 0.588 | -1.503 | 6.239 | -1.899 | -5.978 | 0.668 | 11.470 | 12.884 | 8.606 | -0.912 | 14.822 | 10.120 | 7.152 | 9.197 | 4.080 | 1.898 | 2.061 | 1.288 | 3.028 | -6.249 |

fq10: above the best competitor in 16/24 scenarios (not in: belgium_4g:bus, norway_3g:train, ireland_5g:driving, belgium_4g:bicycle, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:train_A)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
ow05_ff12: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
fq05: above the best competitor in 14/24 scenarios (not in: belgium_4g:bus, norway_3g:train, ireland_5g:driving, norway_3g:metro, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:train_A)
fq20: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_A)
fq05_m2: above the best competitor in 13/24 scenarios (not in: belgium_4g:bus, belgium_4g:tram, ireland_5g:static, norway_3g:train, ireland_5g:driving, norway_3g:metro, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:bus_A)
fq10_m2: above the best competitor in 15/24 scenarios (not in: belgium_4g:bus, norway_3g:train, ireland_5g:driving, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:train_A)
fq20_m2: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_A)
E_fq10: above the best competitor in 16/24 scenarios (not in: belgium_4g:bus, norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_A)
E_fq20: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_A)

## fq10 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.460 | [+1.273, +1.666] | 681/879 | 3.6e-42 | 1.7e-71 | BETTER |
| pooled | bola | +0.636 | [+0.497, +0.780] | 560/879 | 1.6e-17 | 8.2e-25 | BETTER |
| pooled | dashjs_dynamic | +1.940 | [+1.772, +2.121] | 758/879 | 8.4e-84 | 1.2e-101 | BETTER |
| pooled | bba0 | +8.992 | [+8.066, +9.942] | 675/879 | 4.8e-66 | 1.3e-74 | BETTER |
| pooled | hlsjs | +3.678 | [+3.181, +4.219] | 728/879 | 1.6e-39 | 1.4e-99 | BETTER |
| pooled | festive | +4.485 | [+4.126, +4.841] | 719/879 | 1.6e-100 | 1.3e-101 | BETTER |
| pooled | robustmpc | +0.613 | [+0.502, +0.723] | 663/879 | 4.5e-26 | 2.4e-48 | BETTER |
| pooled | pensieve_v12 | +1.448 | [+1.169, +1.752] | 643/879 | 3.6e-21 | 6.3e-37 | BETTER |
| pooled | pensieve_ctrl13 | +1.490 | [+1.211, +1.799] | 641/879 | 6.7e-22 | 2.8e-35 | BETTER |
| easy | dashjs_throughput | +0.944 | [+0.513, +1.347] | 28/37 | 8.6e-05 | 9.3e-05 | BETTER |
| easy | bola | +1.849 | [+1.325, +2.375] | 36/37 | 6.6e-08 | 1.7e-06 | BETTER |
| easy | dashjs_dynamic | +2.330 | [+1.752, +2.900] | 34/37 | 2.5e-09 | 1.8e-08 | BETTER |
| easy | bba0 | +0.366 | [-0.132, +0.848] | 26/37 | 0.16 | 0.084 | tie |
| easy | hlsjs | +2.054 | [+1.297, +2.875] | 27/37 | 1.9e-05 | 4.7e-05 | BETTER |
| easy | festive | +11.631 | [+10.481, +12.706] | 37/37 | 1.2e-20 | 1.4e-07 | BETTER |
| easy | robustmpc | +1.350 | [+0.944, +1.744] | 35/37 | 1.7e-07 | 1.2e-07 | BETTER |
| easy | pensieve_v12 | +1.403 | [+0.522, +2.431] | 28/37 | 0.008 | 0.003 | BETTER |
| easy | pensieve_ctrl13 | +1.257 | [+0.408, +2.223] | 26/37 | 0.012 | 0.022 | BETTER |
| medium | dashjs_throughput | +1.445 | [+1.192, +1.744] | 394/507 | 4.6e-22 | 2.5e-39 | BETTER |
| medium | bola | +0.727 | [+0.547, +0.911] | 334/507 | 2.4e-14 | 1e-17 | BETTER |
| medium | dashjs_dynamic | +2.044 | [+1.820, +2.287] | 442/507 | 3e-51 | 1.6e-58 | BETTER |
| medium | bba0 | +9.318 | [+8.089, +10.602] | 389/507 | 8.1e-40 | 4.3e-42 | BETTER |
| medium | hlsjs | +3.713 | [+3.120, +4.366] | 417/507 | 4.3e-27 | 6.6e-57 | BETTER |
| medium | festive | +5.104 | [+4.627, +5.587] | 424/507 | 9.9e-70 | 3.2e-63 | BETTER |
| medium | robustmpc | +0.604 | [+0.468, +0.739] | 382/507 | 1.6e-16 | 6.2e-27 | BETTER |
| medium | pensieve_v12 | +1.545 | [+1.140, +1.998] | 356/507 | 7e-12 | 2.8e-17 | BETTER |
| medium | pensieve_ctrl13 | +1.554 | [+1.151, +2.002] | 354/507 | 5.2e-12 | 7.7e-16 | BETTER |
| hard | dashjs_throughput | +1.540 | [+1.252, +1.849] | 259/335 | 1.2e-20 | 5.3e-31 | BETTER |
| hard | bola | +0.364 | [+0.125, +0.612] | 190/335 | 0.0038 | 0.00044 | BETTER |
| hard | dashjs_dynamic | +1.739 | [+1.471, +2.024] | 282/335 | 4.7e-28 | 3.5e-40 | BETTER |
| hard | bba0 | +9.452 | [+7.963, +10.998] | 260/335 | 7.1e-28 | 3.1e-34 | BETTER |
| hard | hlsjs | +3.805 | [+2.926, +4.868] | 284/335 | 1.5e-13 | 8.4e-41 | BETTER |
| hard | festive | +2.760 | [+2.283, +3.254] | 258/335 | 4.4e-24 | 1.9e-32 | BETTER |
| hard | robustmpc | +0.544 | [+0.360, +0.740] | 246/335 | 4.9e-08 | 3.1e-18 | BETTER |
| hard | pensieve_v12 | +1.307 | [+0.934, +1.709] | 259/335 | 2.2e-10 | 1.4e-20 | BETTER |
| hard | pensieve_ctrl13 | +1.420 | [+1.025, +1.843] | 261/335 | 4e-11 | 1.4e-21 | BETTER |

Significantly better than every competitor: pooled: YES, easy: no, medium: YES, hard: YES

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
| fq10 | 3.496 | 1.870 | -1.826 | -10.008 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| ow05_ff12 | 3.755 | 2.424 | -1.801 | -10.252 |
| fq05 | 3.377 | 1.812 | -1.806 | -10.044 |
| fq20 | 3.620 | 2.145 | -1.821 | -9.967 |
| fq05_m2 | 3.299 | 1.689 | -1.781 | -9.714 |
| fq10_m2 | 3.413 | 1.812 | -1.833 | -10.099 |
| fq20_m2 | 3.561 | 1.914 | -1.826 | -9.994 |
| E_fq10 | 3.595 | 1.870 | -1.877 | -10.305 |
| E_fq20 | 3.644 | 1.938 | -1.958 | -11.505 |

fq10 CVaR10 minus each competitor's: dashjs_throughput +4.995, bola +0.950, dashjs_dynamic +4.298, bba0 +38.059, hlsjs +14.381, festive +2.235, robustmpc +0.371, pensieve_v12 +5.549, pensieve_ctrl13 +6.080

## Every benchmark metric, pooled (mean per session; last columns: fq10 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | fq10 | E | ow05_ff12 | fq05 | fq20 | fq05_m2 | fq10_m2 | fq20_m2 | E_fq10 | E_fq20 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.496 | 3.785 | 3.755 | 3.377 | 3.620 | 3.299 | 3.413 | 3.561 | 3.595 | 3.644 | +0.613 | 1.7e-48 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 4.739 | 5.497 | 5.055 | 4.603 | 4.885 | 4.470 | 4.642 | 4.819 | 5.003 | 5.205 | +0.450 | 3.6e-44 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.114 | -1.189 | -0.024 | -0.184 | -0.056 | -0.105 | -0.158 | -0.097 | -0.497 | -0.895 | +1.085 | 2.9e-47 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 1.984 | 2.073 | 2.030 | 1.954 | 2.010 | 1.938 | 1.968 | 2.000 | 2.034 | 2.051 | +0.035 | 1.2e-09 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.153 | 8.862 | 8.427 | 7.993 | 8.294 | 7.872 | 8.049 | 8.244 | 8.504 | 8.665 | +0.390 | 7.4e-34 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.847 | 2.916 | 2.878 | 2.829 | 2.865 | 2.819 | 2.840 | 2.862 | 2.882 | 2.903 | +0.073 | 6.5e-26 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 5.718 | 6.741 | 6.088 | 5.567 | 5.889 | 5.422 | 5.623 | 5.828 | 6.106 | 6.373 | +0.551 | 1.1e-56 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.520 | 0.641 | 0.554 | 0.506 | 0.536 | 0.492 | 0.510 | 0.529 | 0.569 | 0.597 | +0.044 | 6.3e-48 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 52.7% | 58.6% | 54.1% | 51.6% | 53.5% | 50.7% | 52.1% | 53.3% | 56.1% | 57.4% | +0.025 | 1.5e-13 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.534 | 5.499 | 3.776 | 3.462 | 3.627 | 3.236 | 3.477 | 3.601 | 4.227 | 4.871 | -0.002 | 0.83 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.590 | 0.999 | 0.612 | 0.575 | 0.598 | 0.545 | 0.562 | 0.586 | 0.812 | 0.884 | -0.009 | 0.9 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 30.5% | 46.8% | 31.9% | 29.2% | 30.9% | 26.7% | 28.7% | 30.0% | 40.3% | 43.1% | +0.017 | 0.3 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.013 | 0.021 | 0.014 | 0.013 | 0.013 | 0.012 | 0.013 | 0.013 | 0.016 | 0.018 | -0.000 | 0.83 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 2.1e-107 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 9.933 | 10.453 | 10.146 | 9.877 | 10.104 | 10.005 | 10.114 | 10.187 | 10.481 | 10.488 | +2.759 | 1.1e-56 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.522 | 0.615 | 0.555 | 0.514 | 0.540 | 0.522 | 0.530 | 0.546 | 0.586 | 0.593 | +0.160 | 8.6e-54 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 5.718 | 6.741 | 6.088 | 5.567 | 5.889 | 5.422 | 5.623 | 5.828 | 6.106 | 6.373 | +0.551 | 1.1e-56 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.699 | 2.341 | 1.778 | 1.676 | 1.730 | 1.602 | 1.680 | 1.721 | 1.925 | 2.136 | -0.222 | 7.7e-38 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.522 | 0.615 | 0.555 | 0.514 | 0.540 | 0.522 | 0.530 | 0.546 | 0.586 | 0.593 | +0.160 | 8.6e-54 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.100 | 3.251 | 3.131 | 3.077 | 3.119 | 3.059 | 3.089 | 3.114 | 3.185 | 3.225 | +0.098 | 4.5e-32 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.356 | 4.197 | 4.344 | 4.365 | 4.352 | 4.380 | 4.368 | 4.358 | 4.271 | 4.242 | +0.006 | 1.8e-16 | better |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.181 | 0.305 | 0.187 | 0.176 | 0.183 | 0.167 | 0.172 | 0.179 | 0.248 | 0.270 | -0.003 | 1 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.274 | 4.324 | 3.417 | 3.231 | 3.341 | 3.055 | 3.268 | 3.327 | 3.646 | 4.041 | -0.456 | 4.4e-39 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.173 | 3.533 | 3.196 | 3.133 | 3.173 | 3.148 | 3.154 | 3.176 | 3.387 | 3.482 | +0.870 | 4e-17 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 14.2% | 13.0% | 14.0% | 14.5% | 14.0% | 14.9% | 14.3% | 14.0% | 13.4% | 13.1% | +0.024 | 3.3e-31 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.787 | 1.849 | 1.813 | 1.764 | 1.796 | 1.709 | 1.747 | 1.775 | 1.773 | 1.808 | +0.395 | 2.4e-66 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.894 | 3.785 | 3.726 | 4.042 | 3.870 | 4.308 | 4.159 | 4.025 | 4.455 | 4.225 | +2.733 | 3.3e-94 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 140.228 | 165.317 | 149.303 | 136.522 | 144.427 | 132.983 | 137.900 | 142.933 | 149.741 | 156.283 | +13.502 | 1.2e-56 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.566 | 10.756 | 11.427 | 11.633 | 11.496 | 11.712 | 11.620 | 11.529 | 11.112 | 10.965 | -0.203 | 8.7e-34 | worse |
| decision time ms | 0.017 | 0.021 | 0.023 | 0.016 | 0.019 | 0.022 | 1.902 | 0.461 | 0.460 | 21.385 | 21.594 | 21.227 | 21.398 | 21.400 | 21.372 | 21.360 | 21.361 | 21.759 | 21.764 | +19.483 | 5.6e-144 | worse |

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
| ow05_ff12 | 4.748 / 0.288 / 3.23 | 0.877 / 0.246 / 1.45 | 5.057 / 0.244 / 5.27 | 4.047 / 0.349 / 4.11 |
| fq05 | 4.050 / 0.274 / 3.12 | 0.765 / 0.238 / 1.43 | 4.576 / 0.211 / 5.14 | 3.669 / 0.319 / 3.68 |
| fq10 | 4.405 / 0.288 / 3.09 | 0.835 / 0.238 / 1.43 | 4.767 / 0.233 / 5.18 | 3.759 / 0.332 / 3.79 |
| fq20 | 4.623 / 0.288 / 3.23 | 0.860 / 0.238 / 1.45 | 4.897 / 0.233 / 5.24 | 3.890 / 0.339 / 3.90 |
| fq05_m2 | 3.822 / 0.274 / 2.97 | 0.764 / 0.214 / 1.08 | 4.376 / 0.189 / 5.13 | 3.611 / 0.290 / 3.44 |
| fq10_m2 | 4.200 / 0.274 / 3.12 | 0.779 / 0.230 / 1.41 | 4.649 / 0.200 / 5.13 | 3.689 / 0.314 / 3.71 |
| fq20_m2 | 4.462 / 0.288 / 3.23 | 0.849 / 0.238 / 1.43 | 4.872 / 0.222 / 5.19 | 3.828 / 0.327 / 3.87 |
| E_fq10 | 4.394 / 0.384 / 3.59 | 0.854 / 0.262 / 1.48 | 4.820 / 0.278 / 5.31 | 3.894 / 0.454 / 4.73 |
| E_fq20 | 4.799 / 0.370 / 3.52 | 0.920 / 0.270 / 1.56 | 5.066 / 0.333 / 5.47 | 3.865 / 0.488 / 5.65 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| ow05_ff12 | 3.755 | 12.121 | 4.823 | 1.213 | 22/24 | 2 | 26 | 4 |
| fq05 | 3.377 | 11.573 | 4.425 | 0.886 | 14/24 | 27 | 29 | 4 |
| fq10 | 3.496 | 11.869 | 4.534 | 1.001 | 16/24 | 18 | 27 | 3 |
| fq20 | 3.620 | 12.019 | 4.650 | 1.133 | 19/24 | 11 | 27 | 3 |
| fq05_m2 | 3.299 | 11.439 | 4.315 | 0.863 | 13/24 | 32 | 29 | 4 |
| fq10_m2 | 3.413 | 11.824 | 4.453 | 0.909 | 15/24 | 22 | 28 | 3 |
| fq20_m2 | 3.561 | 11.982 | 4.600 | 1.058 | 19/24 | 12 | 26 | 4 |
| E_fq10 | 3.595 | 12.254 | 4.651 | 1.040 | 16/24 | 14 | 33 | 5 |
| E_fq20 | 3.644 | 12.421 | 4.776 | 0.961 | 19/24 | 12 | 36 | 3 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ow05_ff12 | fq05 | fq10 | fq20 | fq05_m2 | fq10_m2 | fq20_m2 | E_fq10 | E_fq20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 3.776 | 3.462 | 3.534 | 3.627 | 3.236 | 3.477 | 3.601 | 4.227 | 4.871 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.612 | 0.575 | 0.590 | 0.598 | 0.545 | 0.562 | 0.586 | 0.812 | 0.884 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.319 | 0.292 | 0.305 | 0.309 | 0.267 | 0.287 | 0.300 | 0.403 | 0.431 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.417 | 3.231 | 3.274 | 3.341 | 3.055 | 3.268 | 3.327 | 3.646 | 4.041 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.146 | 9.877 | 9.933 | 10.104 | 10.005 | 10.114 | 10.187 | 10.481 | 10.488 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.555 | 0.514 | 0.522 | 0.540 | 0.522 | 0.530 | 0.546 | 0.586 | 0.593 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.726 | 4.042 | 3.894 | 3.870 | 4.308 | 4.159 | 4.025 | 4.455 | 4.225 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.088 | 5.567 | 5.718 | 5.889 | 5.422 | 5.623 | 5.828 | 6.106 | 6.373 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.878 | 2.829 | 2.847 | 2.865 | 2.819 | 2.840 | 2.862 | 2.882 | 2.903 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.024 | -0.184 | -0.114 | -0.056 | -0.105 | -0.158 | -0.097 | -0.497 | -0.895 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.030 | 1.954 | 1.984 | 2.010 | 1.938 | 1.968 | 2.000 | 2.034 | 2.051 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.200 | 2.863 | 2.974 | 3.080 | 2.777 | 2.883 | 3.014 | 3.009 | 3.050 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 2.089 | 1.836 | 1.930 | 2.001 | 1.733 | 1.824 | 1.921 | 1.837 | 1.864 |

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

### all / ow05_ff12: failed checks

* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.039 (p 0.0053)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 3.5e-09)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.031 (p 0.044)
* secondary, significantly worse: longest stall s vs bola: +0.312 (p 0.00018)
* secondary, significantly worse: longest stall s vs festive: +0.480 (p 0.0003)
* secondary, significantly worse: switches vs dashjs_throughput: +3.280 (p 3.9e-83)
* secondary, significantly worse: switches vs hlsjs: +7.895 (p 1.7e-130)
* secondary, significantly worse: switches vs festive: +6.720 (p 4.8e-135)
* secondary, significantly worse: switches vs robustmpc: +2.972 (p 1.7e-64)
* secondary, significantly worse: switches vs pensieve_v12: +1.614 (p 1e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.356 (p 1.2e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.182 (p 2.7e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.417 (p 2.1e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.505 (p 1.2e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.193 (p 1.5e-76)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.175 (p 1.2e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.160 (p 7e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.165 (p 2e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.614 (p 1.1e-119)
* secondary, significantly worse: oscillations vs festive: +3.526 (p 1.3e-119)
* secondary, significantly worse: oscillations vs robustmpc: +2.564 (p 1.2e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.451 (p 6.3e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.199 (p 0.002)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 1.6e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.673 (p 1.9e-42)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.033 (p 0.00015)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.073 (p 0.31)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.240 (p 0.11)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.013 (p 0.43)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.018 (p 0.096)

### all / fq05: failed checks

* mean easy vs bba0: tie (+0.070, p 0.83)
* per-session easy vs bba0: won 24/37, median +0.265, p 0.25
* mean easy vs pensieve_v12: tie (+1.107, p 0.056)
* mean easy vs pensieve_ctrl13: tie (+0.961, p 0.079)
* per-session easy vs pensieve_ctrl13: won 25/37, median +0.296, p 0.064
* mean hard vs bola: tie (+0.249, p 0.056)
* per-session hard vs bola: won 178/335, median +0.031, p 0.061
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.082
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 17/37, median -0.510
* scenario ireland_5g:driving per-session vs bola: won 18/37, median -0.039
* scenario ireland_5g:driving per-session vs bba0: won 12/37, median -1.043
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.090
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.163
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.410
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.213
* scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.165
* scenario belgium_4g:bus: 12.819 vs best competitor 13.966
* scenario norway_3g:train: -1.424 vs best competitor -1.244
* scenario ireland_5g:driving: 4.698 vs best competitor 5.205
* scenario norway_3g:metro: -6.078 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.744 vs best competitor 11.464
* scenario belgium_4g:foot: 12.443 vs best competitor 12.498
* scenario belgium_4g:train: 6.733 vs best competitor 8.808
* scenario ireland_4g:pedestrian_B: 8.844 vs best competitor 9.200
* scenario ireland_4g:bus_A: 1.988 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.722 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.067 (p 2.3e-05)
* secondary, significantly worse: longest stall s vs bola: +0.126 (p 0.021)
* secondary, significantly worse: switches vs dashjs_throughput: +3.011 (p 1.4e-66)
* secondary, significantly worse: switches vs hlsjs: +7.627 (p 7.3e-131)
* secondary, significantly worse: switches vs festive: +6.452 (p 7.3e-131)
* secondary, significantly worse: switches vs robustmpc: +2.703 (p 1e-53)
* secondary, significantly worse: switches vs pensieve_v12: +1.346 (p 5.3e-17)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.088 (p 1.4e-11)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.140 (p 4.3e-43)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.376 (p 6.4e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.464 (p 3.2e-136)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.152 (p 2e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.133 (p 3.2e-34)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.119 (p 2.7e-23)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.481 (p 2.1e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.931 (p 8.8e-122)
* secondary, significantly worse: oscillations vs festive: +3.842 (p 2.7e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.881 (p 1.2e-96)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.767 (p 1.9e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.515 (p 3.9e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.734 (p 6.3e-54)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.367 (p 3.7e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.194 (p 4.2e-60)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.071 (p 1.5e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.081 (p 3.9e-16)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.006 (p 0.00017)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.067 (p 1.1e-10)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.026 (p 0.00037)
* secondary, significantly worse: log QoE vs bola: -0.047 (p 0.031)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.013 (p 0.38)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.005 (p 0.79)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.295 (p 0.054)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.342 (p 0.16)

### all / fq10: failed checks

* mean easy vs bba0: tie (+0.366, p 0.16)
* per-session easy vs bba0: won 26/37, median +0.265, p 0.084
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 14/37, median -0.692
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.024
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.020
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.288
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.071
* scenario belgium_4g:bus: 13.757 vs best competitor 13.966
* scenario norway_3g:train: -1.421 vs best competitor -1.244
* scenario ireland_5g:driving: 5.190 vs best competitor 5.205
* scenario belgium_4g:bicycle: 11.289 vs best competitor 11.464
* scenario belgium_4g:train: 7.169 vs best competitor 8.808
* scenario ireland_4g:pedestrian_B: 9.192 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.022 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.555 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 4.9e-07)
* secondary, significantly worse: longest stall s vs bola: +0.169 (p 0.0035)
* secondary, significantly worse: longest stall s vs festive: +0.338 (p 0.022)
* secondary, significantly worse: switches vs dashjs_throughput: +3.067 (p 1.7e-73)
* secondary, significantly worse: switches vs hlsjs: +7.683 (p 8.6e-131)
* secondary, significantly worse: switches vs festive: +6.507 (p 5.3e-133)
* secondary, significantly worse: switches vs robustmpc: +2.759 (p 5.5e-57)
* secondary, significantly worse: switches vs pensieve_v12: +1.402 (p 3.1e-19)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.143 (p 1.8e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.149 (p 3.9e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.384 (p 1.3e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.472 (p 5.1e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.160 (p 7.3e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.142 (p 1.1e-40)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.127 (p 2.5e-28)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.333 (p 2.3e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.783 (p 1.9e-121)
* secondary, significantly worse: oscillations vs festive: +3.694 (p 2.3e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.733 (p 1.7e-94)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.619 (p 6.7e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.367 (p 2.4e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.583 (p 1.9e-41)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.216 (p 0.0035)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.043 (p 6.7e-55)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.191 (p 0.0013)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.064 (p 8.6e-12)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.049 (p 5.3e-07)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.025 (p 0.069)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.27)
* secondary, worse mean (n.s.): log QoE vs bola: -0.017 (p 1)

### all / fq20: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.184
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.012
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.196
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* scenario ireland_4g:train_A per-session vs bola: won 19/42, median -0.048
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.348 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.309 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.352 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs bola: +0.030 (p 0.032)
* secondary, significantly worse: sessions with a stall vs festive: +0.084 (p 1.1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.236 (p 0.00094)
* secondary, significantly worse: longest stall s vs festive: +0.405 (p 0.0055)
* secondary, significantly worse: switches vs dashjs_throughput: +3.238 (p 6.5e-80)
* secondary, significantly worse: switches vs hlsjs: +7.853 (p 8.5e-131)
* secondary, significantly worse: switches vs festive: +6.678 (p 4.4e-135)
* secondary, significantly worse: switches vs robustmpc: +2.929 (p 2e-63)
* secondary, significantly worse: switches vs pensieve_v12: +1.572 (p 5.3e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.314 (p 4.1e-17)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.166 (p 3.5e-64)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.402 (p 1.6e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.490 (p 7.5e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.177 (p 1.3e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.159 (p 2.8e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.145 (p 1.8e-36)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.309 (p 4.1e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.759 (p 2.7e-121)
* secondary, significantly worse: oscillations vs festive: +3.670 (p 1.4e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.709 (p 8.6e-95)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.595 (p 7.5e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.344 (p 3.2e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.412 (p 1.3e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.872 (p 4e-49)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.020 (p 1.4e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.045 (p 1.3e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.031 (p 0.00077)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.091 (p 0.34)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.022 (p 0.16)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.045 (p 0.66)

### all / fq05_m2: failed checks

* mean easy vs dashjs_throughput: tie (+0.514, p 0.13)
* mean easy vs bba0: tie (-0.064, p 0.86)
* per-session easy vs bba0: won 24/37, median +0.265, p 0.41
* mean easy vs pensieve_v12: tie (+0.973, p 0.11)
* per-session easy vs pensieve_v12: won 26/37, median +0.265, p 0.073
* mean easy vs pensieve_ctrl13: tie (+0.827, p 0.15)
* per-session easy vs pensieve_ctrl13: won 26/37, median +0.296, p 0.081
* mean hard vs bola: tie (+0.226, p 0.07)
* per-session hard vs bola: won 162/335, median -0.004, p 0.55
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.123
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 15/37, median -0.696
* scenario ireland_5g:driving per-session vs bola: won 16/37, median -0.345
* scenario ireland_5g:driving per-session vs bba0: won 11/37, median -1.840
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.079
* scenario norway_3g:tram per-session vs bola: won 48/107, median -0.024
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.302
* scenario ireland_4g:bus_A per-session vs bola: won 2/17, median -0.419
* scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.069
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.139
* scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.110
* scenario belgium_4g:bus: 12.214 vs best competitor 13.966
* scenario belgium_4g:tram: 10.581 vs best competitor 10.857
* scenario ireland_5g:static: 10.936 vs best competitor 11.180
* scenario norway_3g:train: -1.438 vs best competitor -1.244
* scenario ireland_5g:driving: 4.269 vs best competitor 5.205
* scenario norway_3g:metro: -5.951 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.775 vs best competitor 11.464
* scenario belgium_4g:foot: 11.899 vs best competitor 12.498
* scenario belgium_4g:train: 7.207 vs best competitor 8.808
* scenario ireland_4g:pedestrian_B: 8.737 vs best competitor 9.200
* scenario ireland_4g:bus_A: 1.774 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.042 (p 0.0059)
* secondary, significantly worse: switches vs dashjs_throughput: +3.139 (p 2.9e-70)
* secondary, significantly worse: switches vs hlsjs: +7.754 (p 3.5e-132)
* secondary, significantly worse: switches vs festive: +6.579 (p 6.2e-132)
* secondary, significantly worse: switches vs robustmpc: +2.830 (p 5.9e-58)
* secondary, significantly worse: switches vs pensieve_v12: +1.473 (p 4.4e-18)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.215 (p 1.6e-12)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.148 (p 3.3e-43)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.384 (p 6.2e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.472 (p 9.4e-136)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.160 (p 8.9e-49)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.141 (p 6.2e-36)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.127 (p 2.5e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.747 (p 2.5e-85)
* secondary, significantly worse: oscillations vs hlsjs: +4.197 (p 3.5e-125)
* secondary, significantly worse: oscillations vs festive: +4.108 (p 1.6e-124)
* secondary, significantly worse: oscillations vs robustmpc: +3.147 (p 1.4e-104)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.033 (p 2.8e-17)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.782 (p 3.1e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.878 (p 2.1e-66)
* secondary, significantly worse: bitrate Mb/s vs bola: -0.072 (p 0.019)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.512 (p 3.8e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.339 (p 3.9e-66)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.216 (p 6.2e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.091 (p 3e-19)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.016 (p 0.0094)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.077 (p 1.4e-13)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.042 (p 1.4e-06)
* secondary, significantly worse: log QoE vs bola: -0.063 (p 0.00015)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.119 (p 0.3)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.487 (p 0.85)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.011 (p 0.51)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.064 (p 0.94)

### all / fq10_m2: failed checks

* mean easy vs bba0: tie (+0.321, p 0.23)
* per-session easy vs bba0: won 26/37, median +0.265, p 0.11
* per-session hard vs bola: won 171/335, median +0.006, p 0.077
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 18/37, median -0.053
* scenario ireland_5g:driving per-session vs bola: won 17/37, median -0.039
* scenario ireland_5g:driving per-session vs bba0: won 13/37, median -0.969
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.090
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.437
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.046
* scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.123
* scenario belgium_4g:bus: 13.578 vs best competitor 13.966
* scenario norway_3g:train: -1.428 vs best competitor -1.244
* scenario ireland_5g:driving: 4.861 vs best competitor 5.205
* scenario norway_3g:metro: -6.084 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.911 vs best competitor 11.464
* scenario belgium_4g:train: 6.624 vs best competitor 8.808
* scenario ireland_4g:pedestrian_B: 9.150 vs best competitor 9.200
* scenario ireland_4g:bus_A: 1.732 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.616 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.061 (p 0.0001)
* secondary, significantly worse: longest stall s vs bola: +0.162 (p 0.02)
* secondary, significantly worse: longest stall s vs festive: +0.331 (p 0.036)
* secondary, significantly worse: switches vs dashjs_throughput: +3.248 (p 3.8e-76)
* secondary, significantly worse: switches vs hlsjs: +7.863 (p 1.8e-131)
* secondary, significantly worse: switches vs festive: +6.688 (p 1.9e-132)
* secondary, significantly worse: switches vs robustmpc: +2.940 (p 2e-60)
* secondary, significantly worse: switches vs pensieve_v12: +1.582 (p 8.8e-22)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.324 (p 2.5e-15)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.156 (p 1e-52)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.392 (p 4.8e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.480 (p 1.3e-137)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.168 (p 1.3e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.149 (p 2.3e-40)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.135 (p 3.2e-28)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.598 (p 4.6e-80)
* secondary, significantly worse: oscillations vs hlsjs: +4.048 (p 3.8e-123)
* secondary, significantly worse: oscillations vs festive: +3.959 (p 6.7e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.998 (p 1.2e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.884 (p 3.3e-15)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.633 (p 5.3e-09)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.678 (p 1.1e-53)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.311 (p 1e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.138 (p 5.1e-59)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.015 (p 6.3e-10)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.071 (p 2.2e-15)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.057 (p 3.4e-10)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.012 (p 0.0026)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.64)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.286 (p 0.08)
* secondary, worse mean (n.s.): log QoE vs bola: -0.033 (p 0.12)

### all / fq20_m2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.547
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.038
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.345
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* scenario ireland_4g:train_A per-session vs bola: won 19/42, median -0.048
* scenario norway_3g:train: -1.412 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.416 vs best competitor 11.464
* scenario belgium_4g:train: 7.278 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.138 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.443 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.075 (p 1.3e-06)
* secondary, significantly worse: longest stall s vs bola: +0.222 (p 0.0034)
* secondary, significantly worse: longest stall s vs festive: +0.391 (p 0.012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.321 (p 1.5e-81)
* secondary, significantly worse: switches vs hlsjs: +7.936 (p 2.4e-131)
* secondary, significantly worse: switches vs festive: +6.761 (p 1.3e-134)
* secondary, significantly worse: switches vs robustmpc: +3.013 (p 2.4e-64)
* secondary, significantly worse: switches vs pensieve_v12: +1.655 (p 9.2e-25)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.397 (p 1.8e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.173 (p 3.8e-64)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.408 (p 6.1e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.497 (p 7.3e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.184 (p 2.3e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.166 (p 2.9e-52)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.152 (p 3.5e-37)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.464 (p 7.4e-79)
* secondary, significantly worse: oscillations vs hlsjs: +3.914 (p 7.1e-123)
* secondary, significantly worse: oscillations vs festive: +3.825 (p 1.3e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.863 (p 1e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.750 (p 8.5e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.498 (p 1.4e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.473 (p 6.9e-38)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.933 (p 8.3e-52)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.081 (p 1.3e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.048 (p 1.9e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.034 (p 7e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.065 (p 0.59)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.13)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.013 (p 0.43)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.106 (p 0.13)

### all / E_fq10: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.327
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.078
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.351
* scenario ireland_4g:train_A per-session vs bola: won 18/42, median -0.111
* scenario belgium_4g:bus: 13.794 vs best competitor 13.966
* scenario norway_3g:train: -1.520 vs best competitor -1.244
* scenario norway_3g:metro: -6.269 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.413 vs best competitor 11.464
* scenario belgium_4g:foot: 12.440 vs best competitor 12.498
* scenario belgium_4g:train: 8.109 vs best competitor 8.808
* scenario ireland_4g:bus_A: 1.825 vs best competitor 2.701
* scenario ireland_4g:train_A: -6.122 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.524 (p 3e-11)
* secondary, significantly worse: rebuffer s vs festive: +0.420 (p 3.7e-06)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.691 (p 7.6e-12)
* secondary, significantly worse: stall events vs bola: +0.147 (p 1e-07)
* secondary, significantly worse: stall events vs festive: +0.073 (p 0.00054)
* secondary, significantly worse: stall events vs robustmpc: +0.213 (p 2e-13)
* secondary, significantly worse: sessions with a stall vs bola: +0.123 (p 4.9e-15)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.083 (p 7.3e-08)
* secondary, significantly worse: sessions with a stall vs festive: +0.177 (p 2.2e-23)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.115 (p 7.7e-12)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.061 (p 0.0002)
* secondary, significantly worse: longest stall s vs bola: +0.541 (p 4.9e-15)
* secondary, significantly worse: longest stall s vs festive: +0.710 (p 9.7e-11)
* secondary, significantly worse: switches vs dashjs_throughput: +3.615 (p 3.5e-82)
* secondary, significantly worse: switches vs hlsjs: +8.231 (p 9.5e-132)
* secondary, significantly worse: switches vs festive: +7.056 (p 3e-137)
* secondary, significantly worse: switches vs robustmpc: +3.307 (p 9.6e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.950 (p 1.3e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.692 (p 8.7e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.212 (p 1.8e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.448 (p 4e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.536 (p 3.8e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.224 (p 7.2e-75)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.205 (p 1.2e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.191 (p 6.6e-48)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.894 (p 1.8e-87)
* secondary, significantly worse: oscillations vs hlsjs: +4.344 (p 1.2e-124)
* secondary, significantly worse: oscillations vs festive: +4.255 (p 2.5e-124)
* secondary, significantly worse: oscillations vs robustmpc: +3.294 (p 6.6e-104)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.180 (p 4.7e-21)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.928 (p 4.9e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.655 (p 5.6e-23)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.029 (p 0.039)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.018 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.013 (p 0.46)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.192 (p 0.16)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.195 (p 0.64)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.015 (p 0.91)

### all / E_fq20: failed checks

* mean hard vs bola: tie (+0.324, p 0.25)
* mean hard vs robustmpc: tie (+0.504, p 0.057)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.488
* scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.336
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.020
* scenario norway_3g:train: -1.503 vs best competitor -1.244
* scenario norway_3g:metro: -5.978 vs best competitor -5.879
* scenario belgium_4g:train: 8.606 vs best competitor 8.808
* scenario ireland_4g:bus_A: 1.898 vs best competitor 2.701
* scenario ireland_4g:train_A: -6.249 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.168 (p 2.9e-17)
* secondary, significantly worse: rebuffer s vs festive: +1.064 (p 1.1e-10)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.335 (p 1.9e-18)
* secondary, significantly worse: stall events vs bola: +0.218 (p 3e-13)
* secondary, significantly worse: stall events vs festive: +0.144 (p 9.7e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.284 (p 1.3e-19)
* secondary, significantly worse: sessions with a stall vs bola: +0.151 (p 3.9e-20)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.111 (p 3.5e-12)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.047 (p 0.0051)
* secondary, significantly worse: sessions with a stall vs festive: +0.206 (p 4.5e-29)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.143 (p 1.9e-16)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.090 (p 7.6e-08)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.041 (p 0.011)
* secondary, significantly worse: longest stall s vs bola: +0.936 (p 2.4e-19)
* secondary, significantly worse: longest stall s vs festive: +1.105 (p 2.5e-14)
* secondary, significantly worse: longest stall s vs robustmpc: +0.311 (p 6.7e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +3.622 (p 4.1e-87)
* secondary, significantly worse: switches vs hlsjs: +8.238 (p 4.1e-130)
* secondary, significantly worse: switches vs festive: +7.063 (p 1.1e-137)
* secondary, significantly worse: switches vs robustmpc: +3.314 (p 2.3e-68)
* secondary, significantly worse: switches vs pensieve_v12: +1.957 (p 7.5e-30)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.699 (p 2.5e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.220 (p 1e-84)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.455 (p 2.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.544 (p 3e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.231 (p 7.1e-84)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.213 (p 2.3e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.198 (p 5.1e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.664 (p 1.5e-84)
* secondary, significantly worse: oscillations vs hlsjs: +4.114 (p 4.9e-123)
* secondary, significantly worse: oscillations vs festive: +4.025 (p 5.3e-123)
* secondary, significantly worse: oscillations vs robustmpc: +3.064 (p 1.2e-102)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.950 (p 4.4e-18)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.699 (p 4.1e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.389 (p 6e-12)
* secondary, significantly worse: QoE mu 50 vs bola: -0.027 (p 1.6e-11)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.019 (p 0.19)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.199 (p 0.12)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.93)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| ow05_ff12 | 4.047 | 11.177 | 5.464 | 1.379 | 10/10 | 1 | 31 | 2 |
| fq05 | 3.669 | 10.665 | 4.994 | 1.139 | 7/10 | 12 | 28 | 5 |
| fq10 | 3.759 | 10.906 | 5.085 | 1.210 | 7/10 | 9 | 28 | 5 |
| fq20 | 3.890 | 11.036 | 5.234 | 1.318 | 8/10 | 7 | 28 | 5 |
| fq05_m2 | 3.611 | 10.591 | 4.873 | 1.168 | 8/10 | 14 | 28 | 8 |
| fq10_m2 | 3.689 | 10.877 | 5.008 | 1.146 | 7/10 | 11 | 28 | 6 |
| fq20_m2 | 3.828 | 11.002 | 5.168 | 1.258 | 8/10 | 7 | 29 | 5 |
| E_fq10 | 3.894 | 11.436 | 5.252 | 1.260 | 8/10 | 4 | 36 | 4 |
| E_fq20 | 3.865 | 11.567 | 5.383 | 1.001 | 8/10 | 7 | 37 | 4 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ow05_ff12 | fq05 | fq10 | fq20 | fq05_m2 | fq10_m2 | fq20_m2 | E_fq10 | E_fq20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.113 | 3.681 | 3.787 | 3.895 | 3.442 | 3.708 | 3.868 | 4.728 | 5.655 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.627 | 0.590 | 0.603 | 0.612 | 0.551 | 0.575 | 0.600 | 0.880 | 0.968 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.349 | 0.319 | 0.332 | 0.339 | 0.290 | 0.314 | 0.327 | 0.454 | 0.488 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.393 | 3.129 | 3.206 | 3.279 | 2.958 | 3.186 | 3.259 | 3.752 | 4.313 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 10.698 | 10.171 | 10.276 | 10.559 | 10.297 | 10.458 | 10.612 | 10.802 | 10.956 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.659 | 0.594 | 0.605 | 0.634 | 0.598 | 0.611 | 0.636 | 0.678 | 0.700 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.771 | 3.990 | 3.866 | 3.885 | 4.283 | 4.137 | 4.037 | 4.454 | 4.303 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.545 | 5.961 | 6.096 | 6.292 | 5.829 | 6.007 | 6.223 | 6.612 | 6.908 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 2.996 | 2.931 | 2.955 | 2.980 | 2.923 | 2.946 | 2.975 | 2.998 | 3.028 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | 0.139 | 0.061 | 0.077 | 0.133 | 0.169 | 0.062 | 0.090 | -0.440 | -1.112 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.245 | 2.162 | 2.193 | 2.223 | 2.148 | 2.178 | 2.213 | 2.255 | 2.264 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.389 | 3.075 | 3.154 | 3.256 | 3.013 | 3.078 | 3.192 | 3.216 | 3.165 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 2.072 | 1.887 | 1.945 | 1.989 | 1.817 | 1.857 | 1.919 | 1.859 | 1.765 |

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

### irish4g / ow05_ff12: failed checks

* per-session easy vs bba0: won 18/26, median +0.301, p 0.052
* secondary, significantly worse: rebuffer s vs bola: +0.221 (p 0.01)
* secondary, significantly worse: rebuffer s vs festive: +0.124 (p 0.028)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.301 (p 0.011)
* secondary, significantly worse: stall events vs robustmpc: +0.061 (p 0.032)
* secondary, significantly worse: sessions with a stall vs bola: +0.080 (p 5.6e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.154 (p 2.6e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.066 (p 0.0004)
* secondary, significantly worse: longest stall s vs bola: +0.463 (p 2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.619 (p 3.5e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.183 (p 2.4e-55)
* secondary, significantly worse: switches vs hlsjs: +8.420 (p 6.5e-90)
* secondary, significantly worse: switches vs festive: +7.293 (p 3.4e-93)
* secondary, significantly worse: switches vs robustmpc: +3.036 (p 5.4e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.932 (p 5.9e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.327 (p 1e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.213 (p 2.3e-50)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.506 (p 6.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.604 (p 1.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 4.8e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.232 (p 1.5e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.246 (p 1.3e-55)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.068 (p 1.1e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.653 (p 8.8e-83)
* secondary, significantly worse: oscillations vs festive: +3.581 (p 5.6e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.585 (p 1.2e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.705 (p 1e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.790 (p 5e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.282 (p 1e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.804 (p 2.6e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.055 (p 3.9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.044 (p 5.3e-05)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.57)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.19)

### irish4g / fq05: failed checks

* mean easy vs bba0: tie (+0.036, p 0.93)
* per-session easy vs bba0: won 15/26, median +0.204, p 0.52
* per-session easy vs pensieve_ctrl13: won 17/26, median +0.296, p 0.058
* mean hard vs bola: tie (+0.281, p 0.099)
* per-session hard vs bola: won 129/241, median +0.057, p 0.12
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.163
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.410
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.213
* scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.165
* scenario ireland_4g:pedestrian_B: 8.844 vs best competitor 9.200
* scenario ireland_4g:bus_A: 1.988 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.722 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs bola: +0.049 (p 0.0044)
* secondary, significantly worse: sessions with a stall vs festive: +0.124 (p 8.3e-10)
* secondary, significantly worse: longest stall s vs bola: +0.199 (p 0.01)
* secondary, significantly worse: longest stall s vs festive: +0.355 (p 0.007)
* secondary, significantly worse: switches vs dashjs_throughput: +2.656 (p 7.4e-39)
* secondary, significantly worse: switches vs hlsjs: +7.893 (p 5.6e-89)
* secondary, significantly worse: switches vs festive: +6.766 (p 2.3e-89)
* secondary, significantly worse: switches vs robustmpc: +2.508 (p 6.5e-32)
* secondary, significantly worse: switches vs pensieve_v12: +1.405 (p 5.9e-13)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.800 (p 1.2e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.149 (p 9.6e-24)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.442 (p 5.6e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.539 (p 3.9e-92)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.163 (p 9.4e-30)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.167 (p 3.8e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.181 (p 3.1e-28)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.286 (p 1.6e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.871 (p 1.8e-82)
* secondary, significantly worse: oscillations vs festive: +3.800 (p 3e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.803 (p 9.4e-65)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.924 (p 6e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.008 (p 1.4e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.866 (p 2.2e-45)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.447 (p 2.6e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.388 (p 1.5e-42)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.120 (p 3e-20)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.109 (p 1.1e-17)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.022 (p 0.0064)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.036 (p 0.058)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.382 (p 0.92)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.044 (p 0.69)
* secondary, worse mean (n.s.): log QoE vs bola: -0.051 (p 0.24)

### irish4g / fq10: failed checks

* mean easy vs bba0: tie (+0.277, p 0.41)
* per-session easy vs bba0: won 17/26, median +0.265, p 0.27
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.288
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.071
* scenario ireland_4g:pedestrian_B: 9.192 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.022 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.555 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs bola: +0.063 (p 0.00029)
* secondary, significantly worse: sessions with a stall vs festive: +0.137 (p 1.3e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.049 (p 0.0086)
* secondary, significantly worse: longest stall s vs bola: +0.277 (p 0.00064)
* secondary, significantly worse: longest stall s vs festive: +0.432 (p 0.00084)
* secondary, significantly worse: switches vs dashjs_throughput: +2.761 (p 9.4e-45)
* secondary, significantly worse: switches vs hlsjs: +7.998 (p 1.4e-89)
* secondary, significantly worse: switches vs festive: +6.871 (p 1.6e-91)
* secondary, significantly worse: switches vs robustmpc: +2.614 (p 3.6e-36)
* secondary, significantly worse: switches vs pensieve_v12: +1.510 (p 2.9e-15)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.905 (p 2.2e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.159 (p 5.9e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.452 (p 2.1e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.550 (p 4.8e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.174 (p 1.1e-36)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.178 (p 4.4e-32)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.192 (p 4.6e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.163 (p 9.9e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.747 (p 1.2e-83)
* secondary, significantly worse: oscillations vs festive: +3.676 (p 8.5e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.680 (p 2.1e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.800 (p 3.4e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.885 (p 5e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.731 (p 8.7e-39)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.312 (p 0.00029)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.253 (p 6.8e-40)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.097 (p 1.1e-15)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.085 (p 2.6e-13)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.037 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.007 (p 0.74)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.247 (p 0.34)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.021 (p 0.49)
* secondary, worse mean (n.s.): log QoE vs bola: -0.021 (p 0.82)

### irish4g / fq20: failed checks

* mean easy vs bba0: tie (+0.408, p 0.19)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.12
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.196
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* scenario ireland_4g:train_A per-session vs bola: won 19/42, median -0.048
* scenario ireland_4g:bus_A: 2.309 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.352 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs bola: +0.069 (p 6.7e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.144 (p 1.2e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.056 (p 0.003)
* secondary, significantly worse: longest stall s vs bola: +0.349 (p 0.00022)
* secondary, significantly worse: longest stall s vs festive: +0.505 (p 0.00025)
* secondary, significantly worse: switches vs dashjs_throughput: +3.044 (p 1.4e-51)
* secondary, significantly worse: switches vs hlsjs: +8.281 (p 7.6e-90)
* secondary, significantly worse: switches vs festive: +7.154 (p 1.2e-92)
* secondary, significantly worse: switches vs robustmpc: +2.897 (p 1.3e-42)
* secondary, significantly worse: switches vs pensieve_v12: +1.793 (p 3.6e-21)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.188 (p 9.1e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.188 (p 1.4e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.481 (p 1.2e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.579 (p 3.8e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.203 (p 1.5e-48)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.207 (p 3.9e-44)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.221 (p 4.9e-44)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.181 (p 9.8e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.766 (p 7.7e-84)
* secondary, significantly worse: oscillations vs festive: +3.695 (p 3e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.698 (p 1.9e-65)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.819 (p 7.8e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.903 (p 8.9e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.536 (p 7.4e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.057 (p 8.1e-36)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.051 (p 0.011)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.071 (p 1.2e-10)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.060 (p 1.6e-08)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.003 (p 0.053)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.083 (p 0.057)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.046 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.48)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.116 (p 0.42)

### irish4g / fq05_m2: failed checks

* mean easy vs bba0: tie (-0.038, p 0.93)
* per-session easy vs bba0: won 15/26, median +0.204, p 0.71
* per-session easy vs pensieve_v12: won 18/26, median +0.327, p 0.058
* mean easy vs pensieve_ctrl13: tie (+1.424, p 0.06)
* per-session easy vs pensieve_ctrl13: won 18/26, median +0.296, p 0.058
* mean hard vs bola: tie (+0.310, p 0.052)
* per-session hard vs bola: won 118/241, median -0.004, p 0.43
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.302
* scenario ireland_4g:bus_A per-session vs bola: won 2/17, median -0.419
* scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.069
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.139
* scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.110
* scenario ireland_4g:pedestrian_B: 8.737 vs best competitor 9.200
* scenario ireland_4g:bus_A: 1.774 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.095 (p 6.6e-07)
* secondary, significantly worse: longest stall s vs festive: +0.184 (p 0.039)
* secondary, significantly worse: switches vs dashjs_throughput: +2.781 (p 1.1e-40)
* secondary, significantly worse: switches vs hlsjs: +8.019 (p 1.2e-89)
* secondary, significantly worse: switches vs festive: +6.892 (p 3.7e-90)
* secondary, significantly worse: switches vs robustmpc: +2.634 (p 2.8e-34)
* secondary, significantly worse: switches vs pensieve_v12: +1.531 (p 4.6e-13)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.925 (p 2.4e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.153 (p 1.5e-23)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.446 (p 1.3e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.543 (p 1.5e-91)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.167 (p 1.6e-30)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.171 (p 1.6e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.185 (p 1.3e-28)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.580 (p 8.8e-53)
* secondary, significantly worse: oscillations vs hlsjs: +4.164 (p 9.9e-85)
* secondary, significantly worse: oscillations vs festive: +4.093 (p 2.5e-84)
* secondary, significantly worse: oscillations vs robustmpc: +3.097 (p 9.6e-71)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.217 (p 2.3e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.302 (p 4.1e-18)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.998 (p 5e-53)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.579 (p 1.3e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.520 (p 1.2e-46)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.118 (p 0.0042)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.128 (p 1.4e-23)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.117 (p 3e-20)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.035 (p 0.00036)
* secondary, significantly worse: log QoE vs bola: -0.065 (p 0.019)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.007 (p 0.74)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.028 (p 0.21)
* secondary, worse mean (n.s.): bitrate Mb/s vs bola: -0.065 (p 0.1)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.514 (p 0.14)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.052 (p 0.26)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.013 (p 0.4)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.050 (p 0.48)

### irish4g / fq10_m2: failed checks

* mean easy vs bba0: tie (+0.248, p 0.46)
* per-session easy vs bba0: won 17/26, median +0.265, p 0.29
* mean hard vs bola: tie (+0.288, p 0.087)
* per-session hard vs bola: won 125/241, median +0.041, p 0.15
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.437
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.046
* scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.123
* scenario ireland_4g:pedestrian_B: 9.150 vs best competitor 9.200
* scenario ireland_4g:bus_A: 1.732 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.616 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs bola: +0.044 (p 0.01)
* secondary, significantly worse: sessions with a stall vs festive: +0.119 (p 3.5e-09)
* secondary, significantly worse: longest stall s vs bola: +0.256 (p 0.0074)
* secondary, significantly worse: longest stall s vs festive: +0.412 (p 0.0033)
* secondary, significantly worse: switches vs dashjs_throughput: +2.942 (p 4e-47)
* secondary, significantly worse: switches vs hlsjs: +8.180 (p 6.4e-90)
* secondary, significantly worse: switches vs festive: +7.053 (p 3.2e-91)
* secondary, significantly worse: switches vs robustmpc: +2.795 (p 4.5e-38)
* secondary, significantly worse: switches vs pensieve_v12: +1.692 (p 7.5e-17)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.086 (p 1.6e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.165 (p 1.4e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.459 (p 5.2e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.556 (p 4.9e-93)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.180 (p 2.1e-36)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.184 (p 4.6e-32)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.198 (p 1.8e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.434 (p 1e-50)
* secondary, significantly worse: oscillations vs hlsjs: +4.019 (p 5.7e-84)
* secondary, significantly worse: oscillations vs festive: +3.947 (p 6.4e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.951 (p 1.7e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.071 (p 3.8e-15)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.156 (p 4.1e-16)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.820 (p 1e-45)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.401 (p 2.7e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.342 (p 2.6e-42)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.105 (p 7.6e-20)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.094 (p 1e-17)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.006 (p 0.02)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.008 (p 0.88)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.031 (p 0.11)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.336 (p 1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.030 (p 0.93)
* secondary, worse mean (n.s.): log QoE vs bola: -0.035 (p 0.47)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.011 (p 0.74)

### irish4g / fq20_m2: failed checks

* mean easy vs bba0: tie (+0.373, p 0.24)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.12
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.345
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* scenario ireland_4g:train_A per-session vs bola: won 19/42, median -0.048
* scenario ireland_4g:bus_A: 2.138 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.443 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00074)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 2.3e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.018)
* secondary, significantly worse: longest stall s vs bola: +0.330 (p 0.00077)
* secondary, significantly worse: longest stall s vs festive: +0.485 (p 0.00068)
* secondary, significantly worse: switches vs dashjs_throughput: +3.097 (p 1.1e-51)
* secondary, significantly worse: switches vs hlsjs: +8.334 (p 9.2e-90)
* secondary, significantly worse: switches vs festive: +7.207 (p 1.5e-92)
* secondary, significantly worse: switches vs robustmpc: +2.949 (p 2.3e-42)
* secondary, significantly worse: switches vs pensieve_v12: +1.846 (p 7.7e-21)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.241 (p 3.3e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.191 (p 3.5e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.484 (p 1.5e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.581 (p 3.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.206 (p 1.7e-47)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.209 (p 7.3e-42)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.223 (p 6.2e-43)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.334 (p 4.4e-50)
* secondary, significantly worse: oscillations vs hlsjs: +3.919 (p 3e-84)
* secondary, significantly worse: oscillations vs festive: +3.847 (p 3e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.851 (p 7.3e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.971 (p 3.5e-14)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.056 (p 9.1e-16)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.604 (p 8.9e-36)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.185 (p 0.017)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.125 (p 1.2e-37)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.077 (p 3.5e-13)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.001 (p 0.024)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.065 (p 2.3e-10)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.056 (p 0.13)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.034 (p 0.26)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.120 (p 0.072)
* secondary, worse mean (n.s.): log QoE vs bola: -0.000 (p 0.28)

### irish4g / E_fq10: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.351
* scenario ireland_4g:train_A per-session vs bola: won 18/42, median -0.111
* scenario ireland_4g:bus_A: 1.825 vs best competitor 2.701
* scenario ireland_4g:train_A: -6.122 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.835 (p 3e-15)
* secondary, significantly worse: rebuffer s vs festive: +0.738 (p 8.7e-10)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.915 (p 2e-14)
* secondary, significantly worse: stall events vs bola: +0.256 (p 8.5e-13)
* secondary, significantly worse: stall events vs festive: +0.207 (p 1.5e-08)
* secondary, significantly worse: stall events vs robustmpc: +0.314 (p 7e-17)
* secondary, significantly worse: sessions with a stall vs bola: +0.185 (p 2.6e-19)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.129 (p 5e-11)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.063 (p 0.00089)
* secondary, significantly worse: sessions with a stall vs festive: +0.259 (p 5.7e-29)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.171 (p 8.4e-16)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.063 (p 0.004)
* secondary, significantly worse: longest stall s vs bola: +0.822 (p 8.2e-17)
* secondary, significantly worse: longest stall s vs festive: +0.978 (p 1e-13)
* secondary, significantly worse: longest stall s vs robustmpc: +0.071 (p 0.00053)
* secondary, significantly worse: switches vs dashjs_throughput: +3.286 (p 1e-50)
* secondary, significantly worse: switches vs hlsjs: +8.524 (p 8.6e-90)
* secondary, significantly worse: switches vs festive: +7.397 (p 5.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.139 (p 2.7e-42)
* secondary, significantly worse: switches vs pensieve_v12: +2.036 (p 2.4e-20)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.431 (p 1.1e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.233 (p 4.8e-46)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.526 (p 8.6e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.623 (p 2.9e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.248 (p 5.3e-52)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.251 (p 1.8e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.265 (p 5.4e-50)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.751 (p 1.3e-55)
* secondary, significantly worse: oscillations vs hlsjs: +4.336 (p 1e-84)
* secondary, significantly worse: oscillations vs festive: +4.264 (p 1.6e-84)
* secondary, significantly worse: oscillations vs robustmpc: +3.268 (p 1.2e-70)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.388 (p 1e-19)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.473 (p 4.9e-23)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.737 (p 1e-13)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.053 (p 0.00054)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.042 (p 0.026)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.003 (p 0.9)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.005 (p 0.87)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.215 (p 0.88)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.008 (p 1)

### irish4g / E_fq20: failed checks

* mean hard vs bola: tie (+0.143, p 0.71)
* mean hard vs robustmpc: tie (+0.330, p 0.37)
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.488
* scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.336
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.020
* scenario ireland_4g:bus_A: 1.898 vs best competitor 2.701
* scenario ireland_4g:train_A: -6.249 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.762 (p 3.1e-21)
* secondary, significantly worse: rebuffer s vs festive: +1.665 (p 7.9e-16)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.842 (p 1e-21)
* secondary, significantly worse: stall events vs bola: +0.344 (p 3.8e-19)
* secondary, significantly worse: stall events vs festive: +0.295 (p 3.9e-12)
* secondary, significantly worse: stall events vs robustmpc: +0.402 (p 7.1e-23)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.037 (p 0.045)
* secondary, significantly worse: sessions with a stall vs bola: +0.219 (p 5.7e-24)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.163 (p 4.4e-15)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.097 (p 9.5e-07)
* secondary, significantly worse: sessions with a stall vs festive: +0.293 (p 3.4e-34)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.205 (p 6.1e-20)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.097 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs bola: +1.383 (p 2.4e-21)
* secondary, significantly worse: longest stall s vs festive: +1.539 (p 1.9e-18)
* secondary, significantly worse: longest stall s vs robustmpc: +0.632 (p 0.038)
* secondary, significantly worse: switches vs dashjs_throughput: +3.441 (p 3.5e-56)
* secondary, significantly worse: switches vs hlsjs: +8.678 (p 1.6e-89)
* secondary, significantly worse: switches vs festive: +7.551 (p 2.1e-94)
* secondary, significantly worse: switches vs robustmpc: +3.293 (p 6.1e-46)
* secondary, significantly worse: switches vs pensieve_v12: +2.190 (p 3.3e-25)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.585 (p 1e-37)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.255 (p 3.7e-56)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.548 (p 4.4e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.645 (p 1.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.269 (p 5.9e-61)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.273 (p 7.3e-57)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.287 (p 2.4e-59)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.600 (p 4.1e-55)
* secondary, significantly worse: oscillations vs hlsjs: +4.185 (p 4.2e-84)
* secondary, significantly worse: oscillations vs festive: +4.114 (p 2.1e-84)
* secondary, significantly worse: oscillations vs robustmpc: +3.117 (p 9.1e-71)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.237 (p 2.5e-20)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.322 (p 8.8e-23)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.441 (p 5.5e-07)
* secondary, significantly worse: QoE mu 50 vs bola: -0.489 (p 0.0038)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.103 (p 5e-11)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.039 (p 0.07)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.023 (p 0.16)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.012 (p 0.72)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.102 (p 0.26)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| ow05_ff12 | 3.157 | 14.353 | 3.698 | 0.787 | 12/14 | 3 | 16 | 7 |
| fq05 | 2.781 | 13.718 | 3.427 | 0.238 | 7/14 | 36 | 25 | 5 |
| fq10 | 2.961 | 14.145 | 3.567 | 0.465 | 9/14 | 20 | 20 | 9 |
| fq20 | 3.068 | 14.341 | 3.625 | 0.658 | 11/14 | 8 | 18 | 7 |
| fq05_m2 | 2.661 | 13.443 | 3.335 | 0.080 | 5/14 | 42 | 26 | 7 |
| fq10_m2 | 2.848 | 14.063 | 3.479 | 0.302 | 8/14 | 28 | 22 | 8 |
| fq20_m2 | 3.015 | 14.301 | 3.601 | 0.545 | 11/14 | 14 | 20 | 7 |
| E_fq10 | 2.983 | 14.186 | 3.595 | 0.475 | 8/14 | 22 | 22 | 7 |
| E_fq20 | 3.191 | 14.438 | 3.710 | 0.859 | 11/14 | 5 | 21 | 10 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ow05_ff12 | fq05 | fq10 | fq20 | fq05_m2 | fq10_m2 | fq20_m2 | E_fq10 | E_fq20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.089 | 3.016 | 3.018 | 3.081 | 2.815 | 3.003 | 3.057 | 3.205 | 3.272 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.581 | 0.543 | 0.564 | 0.571 | 0.533 | 0.536 | 0.557 | 0.675 | 0.713 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.256 | 0.239 | 0.249 | 0.249 | 0.221 | 0.232 | 0.246 | 0.298 | 0.315 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.465 | 3.441 | 3.413 | 3.469 | 3.253 | 3.434 | 3.467 | 3.430 | 3.487 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.017 | 9.277 | 9.232 | 9.173 | 9.408 | 9.412 | 9.318 | 9.827 | 9.533 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.344 | 0.350 | 0.354 | 0.347 | 0.366 | 0.364 | 0.363 | 0.397 | 0.375 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.633 | 4.149 | 3.952 | 3.841 | 4.360 | 4.204 | 4.000 | 4.457 | 4.066 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.154 | 4.761 | 4.946 | 5.067 | 4.592 | 4.839 | 5.021 | 5.072 | 5.280 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.637 | 2.621 | 2.627 | 2.631 | 2.606 | 2.623 | 2.632 | 2.643 | 2.648 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.359 | -0.683 | -0.505 | -0.442 | -0.664 | -0.608 | -0.479 | -0.613 | -0.451 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.592 | 1.528 | 1.557 | 1.575 | 1.508 | 1.538 | 1.566 | 1.582 | 1.617 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.813 | 2.432 | 2.607 | 2.720 | 2.295 | 2.484 | 2.652 | 2.586 | 2.816 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.126 | 1.732 | 1.900 | 2.026 | 1.563 | 1.756 | 1.926 | 1.792 | 2.067 |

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

### v3pool / ow05_ff12: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.478 (p 5.8e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.896 (p 0.0069)
* secondary, significantly worse: switches vs hlsjs: +6.824 (p 3.2e-40)
* secondary, significantly worse: switches vs festive: +5.550 (p 1.1e-41)
* secondary, significantly worse: switches vs robustmpc: +2.841 (p 7.9e-21)
* secondary, significantly worse: switches vs pensieve_v12: +0.965 (p 0.00042)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.118 (p 7.5e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.235 (p 9.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.121 (p 5.9e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.058 (p 5.5e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.363 (p 4.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.536 (p 4.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.412 (p 8.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.522 (p 2.9e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.407 (p 3.5e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.116 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.001 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.197 (p 0.7)
* secondary, worse mean (n.s.): oscillations vs bola: +0.062 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.249 (p 0.13)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.071 (p 0.075)

### v3pool / fq05: failed checks

* mean pooled vs pensieve_v12: tie (+0.178, p 0.28)
* mean easy vs dashjs_throughput: tie (+0.177, p 0.76)
* per-session easy vs dashjs_throughput: won 7/11, median +0.080, p 0.72
* mean easy vs bola: tie (+1.305, p 0.073)
* per-session easy vs bola: won 9/11, median +1.122, p 0.087
* mean easy vs dashjs_dynamic: tie (+1.231, p 0.12)
* per-session easy vs dashjs_dynamic: won 9/11, median +1.059, p 0.14
* mean easy vs bba0: tie (+0.148, p 0.82)
* per-session easy vs bba0: won 9/11, median +0.367, p 0.31
* mean easy vs hlsjs: tie (+0.843, p 0.29)
* per-session easy vs hlsjs: won 8/11, median +0.567, p 0.13
* mean easy vs robustmpc: tie (+0.820, p 0.16)
* per-session easy vs robustmpc: won 9/11, median +0.970, p 0.14
* mean easy vs pensieve_v12: tie (-0.287, p 0.57)
* per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.37
* mean easy vs pensieve_ctrl13: tie (-0.310, p 0.57)
* per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.76
* mean medium vs pensieve_v12: tie (+0.108, p 0.38)
* mean hard vs bola: tie (+0.167, p 0.33)
* per-session hard vs bola: won 49/94, median +0.018, p 0.35
* mean hard vs pensieve_v12: tie (+0.368, p 0.38)
* per-session hard vs pensieve_v12: won 63/94, median +0.151, p 0.077
* mean hard vs pensieve_ctrl13: tie (+0.450, p 0.24)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.082
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 17/37, median -0.510
* scenario ireland_5g:driving per-session vs bola: won 18/37, median -0.039
* scenario ireland_5g:driving per-session vs bba0: won 12/37, median -1.043
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.090
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* scenario belgium_4g:bus: 12.819 vs best competitor 13.966
* scenario norway_3g:train: -1.424 vs best competitor -1.244
* scenario ireland_5g:driving: 4.698 vs best competitor 5.205
* scenario norway_3g:metro: -6.078 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.744 vs best competitor 11.464
* scenario belgium_4g:foot: 12.443 vs best competitor 12.498
* scenario belgium_4g:train: 6.733 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.737 (p 2.2e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.156 (p 0.0012)
* secondary, significantly worse: switches vs hlsjs: +7.083 (p 1.1e-41)
* secondary, significantly worse: switches vs festive: +5.810 (p 1.3e-41)
* secondary, significantly worse: switches vs robustmpc: +3.100 (p 2.9e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.225 (p 2.9e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.124 (p 2e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.241 (p 9.6e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.311 (p 1.1e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.127 (p 1.2e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.064 (p 1.2e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.879 (p 4.3e-30)
* secondary, significantly worse: oscillations vs bola: +0.578 (p 0.017)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.765 (p 0.0025)
* secondary, significantly worse: oscillations vs hlsjs: +4.052 (p 4e-40)
* secondary, significantly worse: oscillations vs festive: +3.927 (p 6.7e-40)
* secondary, significantly worse: oscillations vs robustmpc: +3.038 (p 5.8e-33)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.446 (p 0.042)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.465 (p 2.4e-10)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.205 (p 0.031)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.800 (p 6.2e-21)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.246 (p 8.8e-07)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.262 (p 0.00018)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.036 (p 0.029)
* secondary, significantly worse: log QoE vs bola: -0.037 (p 0.024)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.043 (p 0.2)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.173 (p 0.58)
* secondary, worse mean (n.s.): switches vs bola: +0.242 (p 0.29)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.6)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs pensieve_v12: -0.016 (p 0.97)

### v3pool / fq10: failed checks

* mean easy vs dashjs_throughput: tie (+0.603, p 0.086)
* per-session easy vs dashjs_throughput: won 7/11, median +0.080, p 0.22
* mean easy vs bba0: tie (+0.575, p 0.19)
* per-session easy vs bba0: won 9/11, median +0.367, p 0.13
* mean easy vs hlsjs: tie (+1.269, p 0.081)
* per-session easy vs hlsjs: won 8/11, median +0.567, p 0.093
* mean easy vs pensieve_v12: tie (+0.140, p 0.46)
* per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.28
* mean easy vs pensieve_ctrl13: tie (+0.117, p 0.62)
* per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.64
* mean hard vs pensieve_v12: tie (+0.595, p 0.1)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 14/37, median -0.692
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.024
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.020
* scenario belgium_4g:bus: 13.757 vs best competitor 13.966
* scenario norway_3g:train: -1.421 vs best competitor -1.244
* scenario ireland_5g:driving: 5.190 vs best competitor 5.205
* scenario belgium_4g:bicycle: 11.289 vs best competitor 11.464
* scenario belgium_4g:train: 7.169 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.692 (p 4.6e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.111 (p 0.002)
* secondary, significantly worse: switches vs hlsjs: +7.038 (p 8.9e-41)
* secondary, significantly worse: switches vs festive: +5.765 (p 1.4e-41)
* secondary, significantly worse: switches vs robustmpc: +3.055 (p 4.3e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.180 (p 2.9e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.128 (p 1e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.245 (p 1.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.315 (p 1.3e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.131 (p 3.5e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.069 (p 1.2e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.682 (p 9.9e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.567 (p 0.025)
* secondary, significantly worse: oscillations vs hlsjs: +3.855 (p 7e-39)
* secondary, significantly worse: oscillations vs festive: +3.730 (p 1.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.841 (p 2.6e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.280 (p 1.4e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.616 (p 6.4e-18)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.062 (p 6.3e-11)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.078 (p 1.1e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.045 (p 0.17)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.010 (p 0.68)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.145 (p 0.39)
* secondary, worse mean (n.s.): switches vs bola: +0.197 (p 0.39)
* secondary, worse mean (n.s.): oscillations vs bola: +0.381 (p 0.092)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.249 (p 0.19)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.021 (p 0.77)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.007 (p 0.54)
* secondary, worse mean (n.s.): log QoE vs bola: -0.009 (p 0.55)

### v3pool / fq20: failed checks

* mean easy vs hlsjs: tie (+1.466, p 0.05)
* mean easy vs pensieve_ctrl13: tie (+0.314, p 0.11)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.184
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.012
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.348 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.633 (p 1.5e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.052 (p 0.0025)
* secondary, significantly worse: switches vs hlsjs: +6.979 (p 1.4e-40)
* secondary, significantly worse: switches vs festive: +5.706 (p 1.9e-42)
* secondary, significantly worse: switches vs robustmpc: +2.997 (p 4.9e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.121 (p 0.0001)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.122 (p 4.4e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.238 (p 1.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.308 (p 4.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.125 (p 4.8e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.062 (p 4.6e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.571 (p 1.3e-28)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.457 (p 0.033)
* secondary, significantly worse: oscillations vs hlsjs: +3.744 (p 1.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.619 (p 1.6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.730 (p 1.3e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.159 (p 0.0018)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.495 (p 2.8e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.108 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.010 (p 0.68)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.006 (p 0.95)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.201 (p 0.73)
* secondary, worse mean (n.s.): switches vs bola: +0.138 (p 0.38)
* secondary, worse mean (n.s.): oscillations vs bola: +0.270 (p 0.11)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.138 (p 0.36)

### v3pool / fq05_m2: failed checks

* mean pooled vs pensieve_v12: tie (+0.058, p 0.79)
* mean pooled vs pensieve_ctrl13: tie (+0.216, p 0.25)
* mean easy vs dashjs_throughput: tie (-0.098, p 0.92)
* per-session easy vs dashjs_throughput: won 7/11, median +0.080, p 0.74
* mean easy vs bola: tie (+1.030, p 0.29)
* per-session easy vs bola: won 9/11, median +1.122, p 0.22
* mean easy vs dashjs_dynamic: tie (+0.956, p 0.37)
* per-session easy vs dashjs_dynamic: won 9/11, median +1.059, p 0.22
* mean easy vs bba0: tie (-0.126, p 0.92)
* per-session easy vs bba0: won 9/11, median +0.367, p 0.36
* mean easy vs hlsjs: tie (+0.568, p 0.56)
* per-session easy vs hlsjs: won 7/11, median +0.199, p 0.33
* mean easy vs robustmpc: tie (+0.546, p 0.52)
* per-session easy vs robustmpc: won 9/11, median +0.970, p 0.36
* mean easy vs pensieve_v12: tie (-0.562, p 0.51)
* per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.39
* mean easy vs pensieve_ctrl13: tie (-0.584, p 0.51)
* per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.79
* mean medium vs pensieve_v12: tie (+0.017, p 0.92)
* mean medium vs pensieve_ctrl13: tie (+0.225, p 0.25)
* mean hard vs bola: tie (+0.009, p 0.96)
* per-session hard vs bola: won 44/94, median -0.014, p 0.87
* mean hard vs robustmpc: tie (+0.173, p 0.4)
* mean hard vs pensieve_v12: tie (+0.210, p 0.67)
* per-session hard vs pensieve_v12: won 61/94, median +0.133, p 0.14
* mean hard vs pensieve_ctrl13: tie (+0.291, p 0.51)
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.123
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 15/37, median -0.696
* scenario ireland_5g:driving per-session vs bola: won 16/37, median -0.345
* scenario ireland_5g:driving per-session vs bba0: won 11/37, median -1.840
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.079
* scenario norway_3g:tram per-session vs bola: won 48/107, median -0.024
* scenario belgium_4g:bus: 12.214 vs best competitor 13.966
* scenario belgium_4g:tram: 10.581 vs best competitor 10.857
* scenario ireland_5g:static: 10.936 vs best competitor 11.180
* scenario norway_3g:train: -1.438 vs best competitor -1.244
* scenario ireland_5g:driving: 4.269 vs best competitor 5.205
* scenario norway_3g:metro: -5.951 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.775 vs best competitor 11.464
* scenario belgium_4g:foot: 11.899 vs best competitor 12.498
* scenario belgium_4g:train: 7.207 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.869 (p 2.5e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.287 (p 0.00045)
* secondary, significantly worse: switches vs hlsjs: +7.215 (p 3.2e-42)
* secondary, significantly worse: switches vs festive: +5.941 (p 6.3e-42)
* secondary, significantly worse: switches vs robustmpc: +3.232 (p 5.5e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.356 (p 3.2e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.140 (p 1.5e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.257 (p 4.4e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.327 (p 7.5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.144 (p 2.1e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.081 (p 6.4e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.090 (p 7.6e-34)
* secondary, significantly worse: oscillations vs bola: +0.789 (p 0.0027)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.976 (p 0.00038)
* secondary, significantly worse: oscillations vs hlsjs: +4.263 (p 3.2e-41)
* secondary, significantly worse: oscillations vs festive: +4.138 (p 5.4e-41)
* secondary, significantly worse: oscillations vs robustmpc: +3.249 (p 6.7e-35)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.657 (p 0.0031)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.634 (p 1.2e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.374 (p 4.9e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.970 (p 1.3e-23)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.415 (p 2.9e-05)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.431 (p 0.0048)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.056 (p 0.0015)
* secondary, significantly worse: log QoE vs bola: -0.058 (p 0.00038)
* secondary, significantly worse: QoE, switch weight 2 vs pensieve_v12: -0.023 (p 0.031)
* secondary, worse mean (n.s.): switches vs bola: +0.374 (p 0.21)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_ctrl13: +0.008 (p 0.34)
* secondary, worse mean (n.s.): bitrate Mb/s vs bola: -0.085 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.017 (p 0.74)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.006 (p 0.91)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.091 (p 0.34)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs pensieve_v12: -0.185 (p 0.57)

### v3pool / fq10_m2: failed checks

* mean pooled vs pensieve_v12: tie (+0.245, p 0.098)
* mean easy vs dashjs_throughput: tie (+0.522, p 0.17)
* per-session easy vs dashjs_throughput: won 7/11, median +0.080, p 0.3
* mean easy vs bba0: tie (+0.494, p 0.3)
* per-session easy vs bba0: won 9/11, median +0.367, p 0.2
* mean easy vs hlsjs: tie (+1.188, p 0.12)
* per-session easy vs hlsjs: won 8/11, median +0.567, p 0.096
* mean easy vs pensieve_v12: tie (+0.058, p 0.83)
* per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.37
* mean easy vs pensieve_ctrl13: tie (+0.035, p 0.9)
* per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.7
* mean medium vs pensieve_v12: tie (+0.160, p 0.15)
* mean hard vs bola: tie (+0.231, p 0.15)
* per-session hard vs bola: won 46/94, median -0.009, p 0.41
* mean hard vs pensieve_v12: tie (+0.433, p 0.26)
* mean hard vs pensieve_ctrl13: tie (+0.514, p 0.14)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 18/37, median -0.053
* scenario ireland_5g:driving per-session vs bola: won 17/37, median -0.039
* scenario ireland_5g:driving per-session vs bba0: won 13/37, median -0.969
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.090
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* scenario belgium_4g:bus: 13.578 vs best competitor 13.966
* scenario norway_3g:train: -1.428 vs best competitor -1.244
* scenario ireland_5g:driving: 4.861 vs best competitor 5.205
* scenario norway_3g:metro: -6.084 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.911 vs best competitor 11.464
* scenario belgium_4g:train: 6.624 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.872 (p 3.2e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.291 (p 0.0006)
* secondary, significantly worse: switches vs hlsjs: +7.218 (p 2.3e-41)
* secondary, significantly worse: switches vs festive: +5.945 (p 2.1e-41)
* secondary, significantly worse: switches vs robustmpc: +3.235 (p 1.6e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.360 (p 3.1e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.138 (p 3.9e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.255 (p 9.5e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.325 (p 1.5e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.142 (p 7e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.079 (p 2e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.934 (p 1.4e-30)
* secondary, significantly worse: oscillations vs bola: +0.633 (p 0.012)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.820 (p 0.0032)
* secondary, significantly worse: oscillations vs hlsjs: +4.107 (p 6e-40)
* secondary, significantly worse: oscillations vs festive: +3.983 (p 8.2e-40)
* secondary, significantly worse: oscillations vs robustmpc: +3.093 (p 3e-33)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.502 (p 0.015)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.387 (p 5.8e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.723 (p 4.8e-20)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.168 (p 8.8e-08)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.184 (p 6.6e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.031 (p 0.13)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.166 (p 0.55)
* secondary, worse mean (n.s.): switches vs bola: +0.377 (p 0.22)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_ctrl13: +0.006 (p 0.27)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.128 (p 0.067)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.46)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.026 (p 0.079)
* secondary, worse mean (n.s.): log QoE vs bola: -0.027 (p 0.071)

### v3pool / fq20_m2: failed checks

* per-session easy vs dashjs_throughput: won 8/11, median +0.813, p 0.067
* mean easy vs bba0: tie (+0.731, p 0.054)
* per-session easy vs bba0: won 9/11, median +0.367, p 0.057
* mean easy vs hlsjs: tie (+1.425, p 0.056)
* mean easy vs pensieve_ctrl13: tie (+0.273, p 0.17)
* per-session easy vs pensieve_ctrl13: won 9/11, median +0.296, p 0.067
* mean hard vs pensieve_v12: tie (+0.676, p 0.056)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.547
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.038
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* scenario norway_3g:train: -1.412 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.416 vs best competitor 11.464
* scenario belgium_4g:train: 7.278 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.779 (p 4.2e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.197 (p 0.00092)
* secondary, significantly worse: switches vs hlsjs: +7.125 (p 4.2e-41)
* secondary, significantly worse: switches vs festive: +5.851 (p 4.4e-42)
* secondary, significantly worse: switches vs robustmpc: +3.142 (p 3.6e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.266 (p 1.8e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.137 (p 5.4e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.254 (p 8.4e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.324 (p 5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.141 (p 4.9e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.078 (p 1.7e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.730 (p 3.7e-30)
* secondary, significantly worse: oscillations vs bola: +0.429 (p 0.044)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.616 (p 0.012)
* secondary, significantly worse: oscillations vs hlsjs: +3.903 (p 1.2e-39)
* secondary, significantly worse: oscillations vs festive: +3.779 (p 2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.889 (p 4.8e-32)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.205 (p 2.9e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.541 (p 2.9e-17)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.002 (p 3.4e-10)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.084 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.007 (p 0.8)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.003 (p 0.92)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.199 (p 0.61)
* secondary, worse mean (n.s.): switches vs bola: +0.284 (p 0.25)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_ctrl13: +0.005 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.298 (p 0.12)

### v3pool / E_fq10: failed checks

* mean easy vs dashjs_throughput: tie (+0.644, p 0.094)
* per-session easy vs dashjs_throughput: won 8/11, median +0.365, p 0.11
* mean easy vs bba0: tie (+0.616, p 0.16)
* per-session easy vs bba0: won 9/11, median +0.306, p 0.17
* mean easy vs hlsjs: tie (+1.310, p 0.093)
* per-session easy vs hlsjs: won 8/11, median +0.648, p 0.093
* mean easy vs pensieve_v12: tie (+0.181, p 0.35)
* per-session easy vs pensieve_v12: won 9/11, median +0.296, p 0.17
* mean easy vs pensieve_ctrl13: tie (+0.158, p 0.48)
* per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.4
* mean hard vs pensieve_v12: tie (+0.605, p 0.13)
* mean hard vs pensieve_ctrl13: tie (+0.687, p 0.051)
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.327
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.078
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* scenario belgium_4g:bus: 13.794 vs best competitor 13.966
* scenario norway_3g:train: -1.520 vs best competitor -1.244
* scenario norway_3g:metro: -6.269 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.413 vs best competitor 11.464
* scenario belgium_4g:foot: 12.440 vs best competitor 12.498
* scenario belgium_4g:train: 8.109 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.059 (p 0.016)
* secondary, significantly worse: switches vs dashjs_throughput: +4.287 (p 1.1e-32)
* secondary, significantly worse: switches vs bola: +0.792 (p 0.038)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.706 (p 2.5e-05)
* secondary, significantly worse: switches vs hlsjs: +7.633 (p 1e-41)
* secondary, significantly worse: switches vs festive: +6.360 (p 8.3e-43)
* secondary, significantly worse: switches vs robustmpc: +3.651 (p 1.1e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.775 (p 1.4e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.171 (p 5.1e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.288 (p 2.5e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.358 (p 4e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.175 (p 7.2e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.112 (p 1.6e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.039 (p 0.0014)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.187 (p 5.7e-33)
* secondary, significantly worse: oscillations vs bola: +0.886 (p 0.0016)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.073 (p 0.00046)
* secondary, significantly worse: oscillations vs hlsjs: +4.360 (p 6.4e-41)
* secondary, significantly worse: oscillations vs festive: +4.235 (p 1.1e-40)
* secondary, significantly worse: oscillations vs robustmpc: +3.346 (p 2.3e-34)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.754 (p 0.001)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.490 (p 1.1e-13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.233 (p 1)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.92)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.010 (p 0.76)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.028 (p 0.25)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.162 (p 0.94)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.183 (p 0.46)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.154 (p 0.35)

### v3pool / E_fq20: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* scenario norway_3g:train: -1.503 vs best competitor -1.244
* scenario norway_3g:metro: -5.978 vs best competitor -5.879
* scenario belgium_4g:train: 8.606 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.076 (p 0.0018)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.045 (p 0.05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.993 (p 3.3e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.412 (p 0.00034)
* secondary, significantly worse: switches vs hlsjs: +7.339 (p 9.9e-41)
* secondary, significantly worse: switches vs festive: +6.066 (p 4.2e-43)
* secondary, significantly worse: switches vs robustmpc: +3.356 (p 1e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.481 (p 1.8e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.149 (p 3.8e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.266 (p 7e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.336 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.152 (p 4.1e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.090 (p 3.4e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.017 (p 0.0021)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.796 (p 9.6e-31)
* secondary, significantly worse: oscillations vs bola: +0.495 (p 0.033)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.682 (p 0.011)
* secondary, significantly worse: oscillations vs hlsjs: +3.969 (p 5.4e-40)
* secondary, significantly worse: oscillations vs festive: +3.844 (p 1.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.955 (p 4.9e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.282 (p 3.3e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.299 (p 0.69)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.045 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.014 (p 0.6)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.007 (p 0.82)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.028 (p 0.36)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.57)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.023 (p 0.59)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.219 (p 0.99)
* secondary, worse mean (n.s.): switches vs bola: +0.498 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.363 (p 0.08)
