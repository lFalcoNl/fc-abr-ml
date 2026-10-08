# v4 development run v4_d8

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
| rl | 12.169 | 4.857 | 0.967 | 3.682 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| ab4 | 12.461 | 4.862 | **1.123** | 3.757 |
| open | 12.169 | 4.868 | 1.004 | 3.703 |
| rl_ab4 | 12.147 | 4.860 | 0.922 | 3.666 |
| rl_ab6 | 11.911 | 4.762 | 0.889 | 3.587 |
| rl_ab8 | 11.690 | 4.561 | 0.814 | 3.433 |
| rl_ev48 | 11.235 | 4.468 | 0.757 | 3.339 |
| rl_ad3 | 12.129 | 4.731 | 0.982 | 3.614 |
| rl_ab6_ev48 | 11.236 | 4.471 | 0.869 | 3.383 |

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
| rl | 14.563 | 14.319 | 11.666 | 12.120 | 0.308 | -1.371 | 6.325 | -2.024 | -6.001 | 0.191 | 11.490 | 12.902 | 8.131 | -0.966 | 14.648 | 9.673 | 7.044 | 9.280 | 4.255 | 2.455 | 1.508 | 0.875 | 2.946 | -5.403 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| ab4 | 14.594 | 14.439 | 11.873 | 12.279 | 0.591 | -1.491 | 6.611 | -1.922 | -5.855 | 0.668 | 11.790 | 13.014 | 8.711 | -0.921 | 14.822 | 10.151 | 7.572 | 9.423 | 4.102 | 2.761 | 2.007 | -0.225 | 3.482 | -6.190 |
| open | 14.563 | 14.319 | 11.666 | 12.200 | 0.303 | -1.046 | 6.325 | -1.821 | -5.945 | 0.183 | 11.490 | 12.902 | 8.131 | -0.958 | 14.648 | 9.673 | 7.044 | 9.280 | 4.261 | 2.454 | 1.498 | 0.872 | 2.959 | -5.395 |
| rl_ab4 | 14.563 | 14.319 | 11.625 | 12.009 | 0.308 | -1.373 | 6.185 | -2.023 | -6.002 | 0.191 | 11.412 | 12.889 | 8.080 | -0.966 | 14.648 | 9.627 | 7.161 | 9.016 | 4.364 | 2.556 | 1.508 | 0.693 | 2.881 | -5.425 |
| rl_ab6 | 14.563 | 14.319 | 11.604 | 12.045 | 0.260 | -1.267 | 6.144 | -2.030 | -6.001 | 0.191 | 11.412 | 12.822 | 7.107 | -0.956 | 14.648 | 9.143 | 6.975 | 8.872 | 4.227 | 2.544 | 1.509 | 0.710 | 2.767 | -5.389 |
| rl_ab8 | 14.386 | 14.319 | 11.442 | 11.710 | 0.260 | -1.263 | 5.681 | -2.032 | -6.002 | 0.191 | 11.187 | 12.613 | 6.366 | -0.961 | 14.648 | 8.746 | 6.379 | 8.513 | 4.034 | 2.524 | 1.503 | 0.643 | 2.650 | -5.217 |
| rl_ev48 | 14.032 | 14.154 | 10.950 | 11.748 | 0.238 | -1.356 | 5.631 | -2.020 | -5.980 | 0.177 | 11.257 | 12.424 | 6.706 | -0.936 | 14.371 | 8.097 | 6.202 | 8.429 | 3.863 | 2.345 | 1.381 | 0.354 | 2.415 | -4.616 |
| rl_ad3 | 14.563 | 14.319 | 11.625 | 11.446 | 0.309 | -1.371 | 5.697 | -2.022 | -6.002 | 0.191 | 11.412 | 12.889 | 7.417 | -0.966 | 14.648 | 9.589 | 7.121 | 8.807 | 4.269 | 2.498 | 1.497 | 0.695 | 3.246 | -5.466 |
| rl_ab6_ev48 | 14.032 | 14.154 | 10.950 | 11.725 | 0.238 | -1.251 | 5.534 | -2.020 | -5.980 | 0.177 | 10.907 | 12.391 | 6.547 | -0.934 | 14.371 | 8.100 | 6.053 | 8.287 | 3.936 | 2.312 | 1.381 | 1.160 | 2.648 | -4.648 |

rl: above the best competitor in 15/24 scenarios (not in: norway_3g:train, norway_3g:ferry, norway_3g:metro, norway_3g:car, belgium_4g:train, norway_3g:tram, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_A)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
ab4: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
open: above the best competitor in 17/24 scenarios (not in: norway_3g:metro, norway_3g:car, belgium_4g:train, norway_3g:tram, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_A)
rl_ab4: above the best competitor in 14/24 scenarios (not in: norway_3g:train, norway_3g:ferry, norway_3g:metro, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, norway_3g:tram, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_A)
rl_ab6: above the best competitor in 12/24 scenarios (not in: norway_3g:bus, norway_3g:train, norway_3g:ferry, norway_3g:metro, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, norway_3g:tram, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_A)
rl_ab8: above the best competitor in 13/24 scenarios (not in: norway_3g:bus, norway_3g:train, norway_3g:ferry, norway_3g:metro, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, norway_3g:tram, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:static_A)
rl_ev48: above the best competitor in 9/24 scenarios (not in: belgium_4g:car, norway_3g:bus, norway_3g:train, norway_3g:ferry, norway_3g:metro, norway_3g:car, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, norway_3g:tram, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:pedestrian_A)
rl_ad3: above the best competitor in 14/24 scenarios (not in: norway_3g:train, norway_3g:ferry, norway_3g:metro, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, norway_3g:tram, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_A)
rl_ab6_ev48: above the best competitor in 11/24 scenarios (not in: belgium_4g:car, norway_3g:bus, norway_3g:train, norway_3g:ferry, norway_3g:metro, norway_3g:car, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, norway_3g:tram, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:static_A)

## rl minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.646 | [+1.435, +1.834] | 752/879 | 8.2e-50 | 7.4e-116 | BETTER |
| pooled | bola | +0.822 | [+0.597, +1.006] | 524/879 | 7e-15 | 2.8e-39 | BETTER |
| pooled | dashjs_dynamic | +2.125 | [+1.895, +2.329] | 802/879 | 3.5e-67 | 8.9e-129 | BETTER |
| pooled | bba0 | +9.178 | [+8.272, +10.109] | 731/879 | 5.1e-70 | 4.7e-102 | BETTER |
| pooled | hlsjs | +3.864 | [+3.341, +4.414] | 710/879 | 1.6e-39 | 7.1e-91 | BETTER |
| pooled | festive | +4.671 | [+4.273, +5.061] | 649/879 | 1e-92 | 5.7e-90 | BETTER |
| pooled | robustmpc | +0.798 | [+0.591, +0.972] | 652/879 | 1.3e-15 | 1.2e-73 | BETTER |
| pooled | pensieve_v12 | +1.634 | [+1.327, +1.952] | 686/879 | 7.4e-23 | 1.3e-68 | BETTER |
| pooled | pensieve_ctrl13 | +1.676 | [+1.400, +1.976] | 623/879 | 1.4e-27 | 1e-53 | BETTER |
| easy | dashjs_throughput | +1.245 | [+0.917, +1.573] | 32/37 | 1.5e-08 | 1.4e-08 | BETTER |
| easy | bola | +2.149 | [+1.673, +2.654] | 37/37 | 4.4e-10 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.630 | [+2.113, +3.164] | 36/37 | 1.7e-11 | 5.8e-11 | BETTER |
| easy | bba0 | +0.667 | [+0.279, +1.066] | 29/37 | 0.0025 | 0.0017 | BETTER |
| easy | hlsjs | +2.355 | [+1.500, +3.289] | 25/37 | 1.6e-05 | 5.2e-05 | BETTER |
| easy | festive | +11.931 | [+10.854, +12.942] | 37/37 | 6.8e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.650 | [+1.292, +2.004] | 36/37 | 1.1e-10 | 9.4e-11 | BETTER |
| easy | pensieve_v12 | +1.704 | [+0.904, +2.643] | 33/37 | 0.0007 | 1.4e-05 | BETTER |
| easy | pensieve_ctrl13 | +1.558 | [+0.778, +2.458] | 31/37 | 0.0011 | 0.00017 | BETTER |
| medium | dashjs_throughput | +1.768 | [+1.581, +1.973] | 442/507 | 1.4e-53 | 1.8e-68 | BETTER |
| medium | bola | +1.050 | [+0.814, +1.243] | 328/507 | 6.1e-20 | 1.6e-33 | BETTER |
| medium | dashjs_dynamic | +2.367 | [+2.116, +2.603] | 472/507 | 2.5e-60 | 1e-76 | BETTER |
| medium | bba0 | +9.640 | [+8.455, +10.890] | 423/507 | 6.4e-44 | 4.3e-61 | BETTER |
| medium | hlsjs | +4.035 | [+3.382, +4.734] | 412/507 | 1.3e-27 | 5e-54 | BETTER |
| medium | festive | +5.427 | [+4.905, +5.938] | 400/507 | 5e-69 | 2.7e-61 | BETTER |
| medium | robustmpc | +0.927 | [+0.700, +1.110] | 387/507 | 2.1e-17 | 1.2e-48 | BETTER |
| medium | pensieve_v12 | +1.868 | [+1.467, +2.297] | 392/507 | 3.3e-17 | 2e-39 | BETTER |
| medium | pensieve_ctrl13 | +1.877 | [+1.473, +2.303] | 360/507 | 2e-17 | 5.2e-31 | BETTER |
| hard | dashjs_throughput | +1.505 | [+1.011, +1.883] | 278/335 | 9.2e-11 | 3.7e-44 | BETTER |
| hard | bola | +0.330 | [-0.142, +0.663] | 159/335 | 0.11 | 0.00055 | tie |
| hard | dashjs_dynamic | +1.705 | [+1.223, +2.065] | 294/335 | 1.8e-13 | 5.8e-48 | BETTER |
| hard | bba0 | +9.417 | [+7.936, +10.962] | 279/335 | 6e-28 | 4.3e-41 | BETTER |
| hard | hlsjs | +3.771 | [+2.848, +4.859] | 273/335 | 8.6e-13 | 1.1e-35 | BETTER |
| hard | festive | +2.725 | [+2.153, +3.284] | 212/335 | 3.4e-18 | 2.2e-22 | BETTER |
| hard | robustmpc | +0.510 | [+0.069, +0.822] | 229/335 | 0.011 | 2.5e-20 | BETTER |
| hard | pensieve_v12 | +1.272 | [+0.727, +1.765] | 261/335 | 2.8e-06 | 5.5e-27 | BETTER |
| hard | pensieve_ctrl13 | +1.385 | [+0.978, +1.815] | 232/335 | 3.7e-10 | 5.3e-21 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: no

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
| rl | 3.682 | 2.221 | -1.462 | -11.067 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| ab4 | 3.757 | 2.489 | -1.798 | -12.120 |
| open | 3.703 | 2.233 | -1.358 | -10.871 |
| rl_ab4 | 3.666 | 2.156 | -1.462 | -10.581 |
| rl_ab6 | 3.587 | 2.109 | -1.462 | -10.614 |
| rl_ab8 | 3.433 | 2.053 | -1.569 | -10.533 |
| rl_ev48 | 3.339 | 1.929 | -1.373 | -10.312 |
| rl_ad3 | 3.614 | 2.042 | -1.555 | -10.149 |
| rl_ab6_ev48 | 3.383 | 1.905 | -1.340 | -9.446 |

rl CVaR10 minus each competitor's: dashjs_throughput +3.937, bola -0.108, dashjs_dynamic +3.239, bba0 +37.000, hlsjs +13.322, festive +1.177, robustmpc -0.688, pensieve_v12 +4.490, pensieve_ctrl13 +5.022

## Every benchmark metric, pooled (mean per session; last columns: rl vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | rl | E | ab4 | open | rl_ab4 | rl_ab6 | rl_ab8 | rl_ev48 | rl_ad3 | rl_ab6_ev48 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.682 | 3.785 | 3.757 | 3.703 | 3.666 | 3.587 | 3.433 | 3.339 | 3.614 | 3.383 | +0.798 | 1.1e-73 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.067 | 5.497 | 5.364 | 5.062 | 4.976 | 4.878 | 4.688 | 4.530 | 4.877 | 4.500 | +0.778 | 6.9e-60 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.343 | -1.189 | -0.914 | -0.247 | -0.140 | -0.165 | -0.214 | -0.124 | -0.056 | 0.135 | +0.857 | 2e-62 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 1.958 | 2.073 | 2.062 | 1.935 | 1.955 | 1.946 | 1.933 | 1.883 | 1.954 | 1.894 | +0.009 | 0.014 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.200 | 8.862 | 8.710 | 8.190 | 8.120 | 8.061 | 7.979 | 7.710 | 8.085 | 7.726 | +0.436 | 9.6e-28 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.843 | 2.916 | 2.901 | 2.845 | 2.827 | 2.820 | 2.819 | 2.789 | 2.824 | 2.785 | +0.069 | 5.1e-17 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.105 | 6.741 | 6.549 | 6.080 | 5.962 | 5.845 | 5.619 | 5.514 | 5.840 | 5.434 | +0.938 | 1.5e-66 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.515 | 0.641 | 0.617 | 0.489 | 0.503 | 0.494 | 0.477 | 0.456 | 0.494 | 0.449 | +0.039 | 2.4e-22 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 52.1% | 58.6% | 57.3% | 52.0% | 51.4% | 51.2% | 51.0% | 49.2% | 51.1% | 49.0% | +0.018 | 2.5e-07 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 4.130 | 5.499 | 5.062 | 4.023 | 3.815 | 3.737 | 3.587 | 3.320 | 3.619 | 3.010 | +0.594 | 0.16 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.637 | 0.999 | 0.843 | 0.597 | 0.595 | 0.565 | 0.520 | 0.480 | 0.570 | 0.464 | +0.038 | 0.09 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 30.1% | 46.8% | 46.8% | 28.0% | 30.1% | 27.5% | 23.1% | 19.2% | 28.0% | 18.8% | +0.014 | 0.36 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.015 | 0.021 | 0.019 | 0.014 | 0.014 | 0.013 | 0.013 | 0.011 | 0.013 | 0.010 | +0.002 | 0.16 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 2.1e-107 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.462 | 10.453 | 10.358 | 9.398 | 10.192 | 10.007 | 9.638 | 11.097 | 10.030 | 10.785 | +3.288 | 4.3e-76 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.529 | 0.615 | 0.594 | 0.518 | 0.505 | 0.493 | 0.470 | 0.546 | 0.499 | 0.522 | +0.167 | 2.8e-77 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.105 | 6.741 | 6.549 | 6.080 | 5.962 | 5.845 | 5.619 | 5.514 | 5.840 | 5.434 | +0.938 | 1.5e-66 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.894 | 2.341 | 2.198 | 1.859 | 1.791 | 1.766 | 1.716 | 1.629 | 1.727 | 1.528 | -0.027 | 1.1e-29 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.529 | 0.615 | 0.594 | 0.518 | 0.505 | 0.493 | 0.470 | 0.546 | 0.499 | 0.522 | +0.167 | 2.8e-77 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.097 | 3.251 | 3.206 | 3.096 | 3.071 | 3.055 | 3.045 | 2.997 | 3.064 | 2.991 | +0.094 | 7.5e-15 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.338 | 4.197 | 4.243 | 4.353 | 4.351 | 4.367 | 4.391 | 4.412 | 4.365 | 4.420 | -0.013 | 4.1e-11 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.195 | 0.305 | 0.258 | 0.183 | 0.182 | 0.173 | 0.159 | 0.147 | 0.174 | 0.142 | +0.011 | 0.07 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.549 | 4.324 | 4.288 | 3.519 | 3.379 | 3.312 | 3.195 | 2.901 | 3.294 | 2.772 | -0.182 | 3.4e-36 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.143 | 3.533 | 3.448 | 3.142 | 3.086 | 3.026 | 2.906 | 2.579 | 3.011 | 2.581 | +0.840 | 1.9e-10 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.5% | 13.0% | 13.0% | 16.0% | 13.5% | 13.5% | 13.5% | 14.3% | 13.5% | 14.3% | +0.017 | 4.6e-26 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.629 | 1.849 | 1.841 | 1.601 | 1.639 | 1.649 | 1.651 | 1.512 | 1.619 | 1.519 | +0.238 | 8.5e-29 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.495 | 3.785 | 3.762 | 2.912 | 3.356 | 3.246 | 2.974 | 3.848 | 3.182 | 3.654 | +2.333 | 1.2e-89 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 149.730 | 165.317 | 160.603 | 149.100 | 146.219 | 143.357 | 137.809 | 135.234 | 143.211 | 133.256 | +23.004 | 1.5e-66 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.672 | 10.756 | 10.953 | 11.826 | 11.744 | 11.801 | 11.923 | 12.093 | 11.798 | 12.121 | -0.097 | 4.7e-07 | worse |
| decision time ms | 0.021 | 0.025 | 0.027 | 0.019 | 0.022 | 0.026 | 2.117 | 0.576 | 0.573 | 24.676 | 25.151 | 25.332 | 24.582 | 24.741 | 24.730 | 24.816 | 24.668 | 24.753 | 24.755 | +22.559 | 5.6e-144 | worse |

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
| ab4 | 4.958 / 0.370 / 3.53 | 0.937 / 0.278 / 1.59 | 5.277 / 0.344 / 5.30 | 3.978 / 0.539 / 5.96 |
| open | 4.893 / 0.274 / 2.86 | 0.860 / 0.151 / 1.25 | 5.206 / 0.233 / 4.63 | 3.933 / 0.315 / 4.67 |
| rl | 4.839 / 0.274 / 3.07 | 0.853 / 0.230 / 1.44 | 5.089 / 0.267 / 5.04 | 3.928 / 0.325 / 4.70 |
| rl_ab4 | 4.732 / 0.274 / 3.07 | 0.847 / 0.230 / 1.41 | 5.065 / 0.267 / 4.99 | 3.923 / 0.325 / 4.24 |
| rl_ab6 | 4.730 / 0.260 / 2.96 | 0.805 / 0.222 / 1.36 | 5.080 / 0.256 / 4.84 | 3.812 / 0.292 / 4.17 |
| rl_ab8 | 4.538 / 0.247 / 2.96 | 0.743 / 0.206 / 1.37 | 4.871 / 0.211 / 4.90 | 3.652 / 0.237 / 3.94 |
| rl_ev48 | 4.412 / 0.178 / 2.87 | 0.769 / 0.183 / 1.21 | 4.887 / 0.222 / 4.40 | 3.518 / 0.192 / 3.66 |
| rl_ad3 | 4.438 / 0.233 / 3.03 | 0.816 / 0.230 / 1.41 | 4.847 / 0.233 / 4.92 | 3.921 / 0.303 / 3.97 |
| rl_ab6_ev48 | 4.402 / 0.178 / 2.79 | 0.750 / 0.183 / 1.20 | 4.867 / 0.211 / 4.39 | 3.593 / 0.186 / 3.21 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| ab4 | 3.757 | 12.461 | 4.862 | 1.123 | 20/24 | 4 | 37 | 2 |
| open | 3.703 | 12.169 | 4.868 | 1.004 | 17/24 | 30 | 25 | 4 |
| rl | 3.682 | 12.169 | 4.857 | 0.967 | 15/24 | 31 | 26 | 7 |
| rl_ab4 | 3.666 | 12.147 | 4.860 | 0.922 | 14/24 | 32 | 25 | 7 |
| rl_ab6 | 3.587 | 11.911 | 4.762 | 0.889 | 12/24 | 36 | 25 | 6 |
| rl_ab8 | 3.433 | 11.690 | 4.561 | 0.814 | 13/24 | 40 | 25 | 6 |
| rl_ev48 | 3.339 | 11.235 | 4.468 | 0.757 | 9/24 | 52 | 31 | 1 |
| rl_ad3 | 3.614 | 12.129 | 4.731 | 0.982 | 14/24 | 32 | 27 | 2 |
| rl_ab6_ev48 | 3.383 | 11.236 | 4.471 | 0.869 | 11/24 | 54 | 32 | 0 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ab4 | open | rl | rl_ab4 | rl_ab6 | rl_ab8 | rl_ev48 | rl_ad3 | rl_ab6_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 5.062 | 4.023 | 4.130 | 3.815 | 3.737 | 3.587 | 3.320 | 3.619 | 3.010 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.843 | 0.597 | 0.637 | 0.595 | 0.565 | 0.520 | 0.480 | 0.570 | 0.464 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.468 | 0.280 | 0.301 | 0.301 | 0.275 | 0.231 | 0.192 | 0.280 | 0.188 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 4.288 | 3.519 | 3.549 | 3.379 | 3.312 | 3.195 | 2.901 | 3.294 | 2.772 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.358 | 9.398 | 10.462 | 10.192 | 10.007 | 9.638 | 11.097 | 10.030 | 10.785 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.594 | 0.518 | 0.529 | 0.505 | 0.493 | 0.470 | 0.546 | 0.499 | 0.522 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.762 | 2.912 | 3.495 | 3.356 | 3.246 | 2.974 | 3.848 | 3.182 | 3.654 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.549 | 6.080 | 6.105 | 5.962 | 5.845 | 5.619 | 5.514 | 5.840 | 5.434 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.901 | 2.845 | 2.843 | 2.827 | 2.820 | 2.819 | 2.789 | 2.824 | 2.785 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.914 | -0.247 | -0.343 | -0.140 | -0.165 | -0.214 | -0.124 | -0.056 | 0.135 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.062 | 1.935 | 1.958 | 1.955 | 1.946 | 1.933 | 1.883 | 1.954 | 1.894 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.163 | 3.185 | 3.153 | 3.161 | 3.094 | 2.963 | 2.792 | 3.115 | 2.860 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 1.975 | 2.148 | 2.094 | 2.150 | 2.108 | 2.024 | 1.700 | 2.118 | 1.815 |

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

### all / ab4: failed checks

* scenario norway_3g:train: -1.491 vs best competitor -1.244
* scenario belgium_4g:train: 8.711 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.225 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.190 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.358 (p 1.6e-21)
* secondary, significantly worse: rebuffer s vs festive: +1.255 (p 2e-14)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.525 (p 8.4e-24)
* secondary, significantly worse: stall events vs bola: +0.177 (p 4.2e-13)
* secondary, significantly worse: stall events vs festive: +0.104 (p 4.3e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.243 (p 6.5e-20)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00015)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 3.3e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.3e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.2e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 1.1e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 7.9e-24)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.126 (p 1.1e-13)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.077 (p 1.6e-06)
* secondary, significantly worse: longest stall s vs bola: +1.183 (p 3e-24)
* secondary, significantly worse: longest stall s vs festive: +1.352 (p 3.1e-18)
* secondary, significantly worse: longest stall s vs robustmpc: +0.558 (p 4.1e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.493 (p 2.3e-91)
* secondary, significantly worse: switches vs hlsjs: +8.108 (p 1.4e-129)
* secondary, significantly worse: switches vs festive: +6.933 (p 3.3e-137)
* secondary, significantly worse: switches vs robustmpc: +3.184 (p 4.5e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.827 (p 6.7e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.569 (p 2.1e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.221 (p 3.1e-100)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.456 (p 5.3e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.544 (p 5.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.232 (p 2e-91)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.214 (p 1.5e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.199 (p 1e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.201 (p 1.7e-77)
* secondary, significantly worse: oscillations vs hlsjs: +3.651 (p 9.8e-121)
* secondary, significantly worse: oscillations vs festive: +3.562 (p 3.6e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.601 (p 6.5e-95)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.487 (p 5.7e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.235 (p 0.00017)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.213 (p 1.2e-11)
* secondary, significantly worse: QoE mu 50 vs bola: -0.046 (p 8.7e-16)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.069 (p 0.23)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.010 (p 0.56)

### all / open: failed checks

* mean hard vs bola: tie (+0.367, p 0.08)
* per-session hard vs bola: won 162/335, median -0.066, p 0.0001
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.092
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.045
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.245
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.149
* scenario norway_3g:metro per-session vs pensieve_v12: won 4/14, median -0.047
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 2/14, median -0.112
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.163
* scenario norway_3g:tram per-session vs festive: won 33/107, median -0.098
* scenario norway_3g:tram per-session vs robustmpc: won 49/107, median -0.031
* scenario norway_3g:tram per-session vs pensieve_v12: won 43/107, median -0.008
* scenario norway_3g:tram per-session vs pensieve_ctrl13: won 31/107, median -0.029
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.388
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.147
* scenario ireland_4g:static_A per-session vs robustmpc: won 18/50, median -0.131
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario norway_3g:car: 0.183 vs best competitor 0.588
* scenario belgium_4g:train: 8.131 vs best competitor 8.808
* scenario norway_3g:tram: -0.958 vs best competitor -0.926
* scenario ireland_4g:bus_A: 2.454 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.498 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.395 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.055 (p 0.0013)
* secondary, significantly worse: longest stall s vs bola: +0.414 (p 0.005)
* secondary, significantly worse: longest stall s vs festive: +0.583 (p 0.0082)
* secondary, significantly worse: switches vs dashjs_throughput: +2.532 (p 2.9e-70)
* secondary, significantly worse: switches vs hlsjs: +7.148 (p 6.8e-129)
* secondary, significantly worse: switches vs festive: +5.973 (p 2.2e-132)
* secondary, significantly worse: switches vs robustmpc: +2.224 (p 2.3e-46)
* secondary, significantly worse: switches vs pensieve_v12: +0.867 (p 2e-08)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.609 (p 5e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 3.8e-59)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.380 (p 2.3e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.468 (p 6e-136)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.156 (p 2.4e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.138 (p 2.5e-47)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.123 (p 5.3e-34)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.352 (p 6.8e-48)
* secondary, significantly worse: oscillations vs hlsjs: +2.801 (p 1.6e-117)
* secondary, significantly worse: oscillations vs festive: +2.712 (p 7.7e-115)
* secondary, significantly worse: oscillations vs robustmpc: +1.751 (p 3e-69)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.221 (p 7.2e-37)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.682 (p 5.5e-43)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.065 (p 1.1e-22)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.051 (p 5e-18)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.045 (p 1.1e-10)
* secondary, significantly worse: log QoE vs bola: -0.066 (p 7.7e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.319 (p 0.99)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.216 (p 0.75)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.487 (p 0.92)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.014 (p 0.9)

### all / rl: failed checks

* mean hard vs bola: tie (+0.330, p 0.11)
* per-session hard vs bola: won 159/335, median -0.075, p 0.00055
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.071
* scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.037
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.115
* scenario norway_3g:train: -1.371 vs best competitor -1.244
* scenario norway_3g:ferry: -2.024 vs best competitor -2.003
* scenario norway_3g:metro: -6.001 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:train: 8.131 vs best competitor 8.808
* scenario norway_3g:tram: -0.966 vs best competitor -0.926
* scenario ireland_4g:bus_A: 2.455 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.508 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.403 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 3.7e-06)
* secondary, significantly worse: longest stall s vs bola: +0.444 (p 0.00071)
* secondary, significantly worse: longest stall s vs festive: +0.612 (p 0.0024)
* secondary, significantly worse: switches vs dashjs_throughput: +3.596 (p 8.9e-102)
* secondary, significantly worse: switches vs hlsjs: +8.212 (p 1.5e-131)
* secondary, significantly worse: switches vs festive: +7.036 (p 1.2e-139)
* secondary, significantly worse: switches vs robustmpc: +3.288 (p 2.8e-76)
* secondary, significantly worse: switches vs pensieve_v12: +1.931 (p 1.3e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.672 (p 3e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.156 (p 8e-79)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.391 (p 1.5e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.480 (p 8.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.167 (p 1.6e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.149 (p 3.8e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.134 (p 4.8e-46)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.934 (p 7.7e-69)
* secondary, significantly worse: oscillations vs hlsjs: +3.383 (p 1.1e-121)
* secondary, significantly worse: oscillations vs festive: +3.295 (p 4.4e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.333 (p 4.6e-90)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.220 (p 0.0091)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.196 (p 1e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.656 (p 6.7e-41)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.068 (p 1.1e-24)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.053 (p 6.7e-20)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.022 (p 3.7e-06)
* secondary, significantly worse: log QoE vs bola: -0.042 (p 0.03)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.427 (p 0.22)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.323 (p 0.54)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.594 (p 0.17)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.038 (p 0.09)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.37)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.173 (p 0.11)

### all / rl_ab4: failed checks

* mean hard vs bola: tie (+0.285, p 0.17)
* per-session hard vs bola: won 157/335, median -0.102, p 0.0035
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.037
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.223
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* scenario norway_3g:train: -1.373 vs best competitor -1.244
* scenario norway_3g:ferry: -2.023 vs best competitor -2.003
* scenario norway_3g:metro: -6.002 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* scenario belgium_4g:train: 8.080 vs best competitor 8.808
* scenario norway_3g:tram: -0.966 vs best competitor -0.926
* scenario ireland_4g:bus_A: 2.556 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.508 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.425 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 3.6e-06)
* secondary, significantly worse: longest stall s vs bola: +0.274 (p 0.0067)
* secondary, significantly worse: longest stall s vs festive: +0.443 (p 0.014)
* secondary, significantly worse: switches vs dashjs_throughput: +3.327 (p 2.4e-93)
* secondary, significantly worse: switches vs hlsjs: +7.942 (p 1.7e-131)
* secondary, significantly worse: switches vs festive: +6.767 (p 7e-140)
* secondary, significantly worse: switches vs robustmpc: +3.018 (p 4.9e-69)
* secondary, significantly worse: switches vs pensieve_v12: +1.661 (p 7.5e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.403 (p 1.7e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.132 (p 9e-64)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.367 (p 1.7e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.456 (p 8.3e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.143 (p 3.3e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.125 (p 2.7e-51)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.110 (p 3.6e-35)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.795 (p 1.1e-63)
* secondary, significantly worse: oscillations vs hlsjs: +3.245 (p 1.1e-121)
* secondary, significantly worse: oscillations vs festive: +3.156 (p 3.2e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.195 (p 1.4e-85)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.339 (p 9.5e-47)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.799 (p 7.4e-52)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.084 (p 1e-28)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.070 (p 5.3e-24)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.025 (p 4.3e-09)
* secondary, significantly worse: log QoE vs bola: -0.045 (p 0.0012)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.111 (p 1)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.008 (p 1)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.279 (p 0.92)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.39)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.081 (p 0.29)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.009 (p 0.83)

### all / rl_ab6: failed checks

* mean easy vs bba0: tie (+0.409, p 0.052)
* mean hard vs bola: tie (+0.252, p 0.22)
* per-session hard vs bola: won 156/335, median -0.105, p 0.023
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.016
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 9/19, median -0.033
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.180
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 26/107, median -0.086
* scenario norway_3g:tram per-session vs festive: won 44/107, median -0.029
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.155
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.223
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.108
* scenario norway_3g:bus: 0.260 vs best competitor 0.274
* scenario norway_3g:train: -1.267 vs best competitor -1.244
* scenario norway_3g:ferry: -2.030 vs best competitor -2.003
* scenario norway_3g:metro: -6.001 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* scenario belgium_4g:train: 7.107 vs best competitor 8.808
* scenario norway_3g:tram: -0.956 vs best competitor -0.926
* scenario ireland_4g:pedestrian_B: 9.143 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.544 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.509 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.389 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.050 (p 0.0015)
* secondary, significantly worse: switches vs dashjs_throughput: +3.141 (p 6.6e-87)
* secondary, significantly worse: switches vs hlsjs: +7.757 (p 1.7e-131)
* secondary, significantly worse: switches vs festive: +6.581 (p 1.6e-139)
* secondary, significantly worse: switches vs robustmpc: +2.833 (p 6.7e-64)
* secondary, significantly worse: switches vs pensieve_v12: +1.476 (p 9.2e-22)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.217 (p 9.2e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.120 (p 1.1e-55)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.355 (p 1.7e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.443 (p 1e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.131 (p 5.8e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.112 (p 5.8e-45)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.098 (p 5.1e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.685 (p 5.9e-58)
* secondary, significantly worse: oscillations vs hlsjs: +3.134 (p 3.2e-121)
* secondary, significantly worse: oscillations vs festive: +3.046 (p 2e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.084 (p 3.9e-81)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.455 (p 1.9e-66)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.089 (p 2.9e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.916 (p 5.1e-65)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.064 (p 0.0026)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.091 (p 1e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.077 (p 9.8e-30)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.034 (p 3.9e-12)
* secondary, significantly worse: log QoE vs bola: -0.054 (p 4.3e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.034 (p 0.13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.201 (p 0.17)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.207 (p 0.16)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.376 (p 0.14)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.016 (p 0.11)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.003 (p 0.63)

### all / rl_ab8: failed checks

* mean easy vs bba0: tie (+0.187, p 0.41)
* per-session easy vs bba0: won 26/37, median +0.265, p 0.26
* mean hard vs bola: tie (+0.177, p 0.39)
* per-session hard vs bola: won 144/335, median -0.143, p 0.17
* mean hard vs robustmpc: tie (+0.357, p 0.073)
* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.036
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.172
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.016
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 9/19, median -0.033
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.051
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.071
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.180
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.076
* scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.005
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.061
* scenario norway_3g:tram per-session vs bola: won 25/107, median -0.082
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.029
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.869
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.230
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.133
* scenario ireland_4g:static_A per-session vs robustmpc: won 20/50, median -0.094
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.108
* scenario ireland_4g:train_A per-session vs bola: won 18/42, median -0.072
* scenario norway_3g:bus: 0.260 vs best competitor 0.274
* scenario norway_3g:train: -1.263 vs best competitor -1.244
* scenario norway_3g:ferry: -2.032 vs best competitor -2.003
* scenario norway_3g:metro: -6.002 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.187 vs best competitor 11.464
* scenario belgium_4g:train: 6.366 vs best competitor 8.808
* scenario norway_3g:tram: -0.961 vs best competitor -0.926
* scenario ireland_4g:pedestrian_B: 8.746 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.524 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.503 vs best competitor 1.853
* secondary, significantly worse: rebuffer s vs robustmpc: +0.051 (p 0.00058)
* secondary, significantly worse: switches vs dashjs_throughput: +2.772 (p 5.9e-76)
* secondary, significantly worse: switches vs hlsjs: +7.388 (p 7.2e-132)
* secondary, significantly worse: switches vs festive: +6.213 (p 1e-138)
* secondary, significantly worse: switches vs robustmpc: +2.464 (p 1.1e-53)
* secondary, significantly worse: switches vs pensieve_v12: +1.107 (p 1.3e-13)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.849 (p 5.8e-11)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.096 (p 5.3e-42)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.332 (p 7.4e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.420 (p 2.5e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.108 (p 2.8e-51)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.089 (p 9.6e-34)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.075 (p 1.8e-20)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.413 (p 4.5e-44)
* secondary, significantly worse: oscillations vs hlsjs: +2.862 (p 7.3e-117)
* secondary, significantly worse: oscillations vs festive: +2.774 (p 5.7e-116)
* secondary, significantly worse: oscillations vs robustmpc: +1.812 (p 9.2e-69)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.682 (p 1.7e-100)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.315 (p 1e-47)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.142 (p 1.2e-92)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.019 (p 3.1e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.091 (p 2e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.077 (p 8e-31)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.047 (p 9.8e-19)
* secondary, significantly worse: log QoE vs bola: -0.067 (p 3.2e-08)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.006 (p 0.74)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.090 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.259 (p 0.6)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.290 (p 0.57)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.016 (p 0.073)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.016 (p 0.17)

### all / rl_ev48: failed checks

* mean easy vs bba0: tie (-0.268, p 0.23)
* per-session easy vs bba0: won 21/37, median +0.184, p 0.58
* mean easy vs pensieve_v12: tie (+0.769, p 0.11)
* per-session easy vs pensieve_v12: won 26/37, median +0.198, p 0.083
* mean easy vs pensieve_ctrl13: tie (+0.623, p 0.17)
* per-session easy vs pensieve_ctrl13: won 25/37, median +0.214, p 0.16
* mean hard vs bola: tie (+0.120, p 0.54)
* per-session hard vs bola: won 131/335, median -0.212, p 0.7
* mean hard vs robustmpc: tie (+0.301, p 0.15)
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.277
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.354
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.008
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 2/11, median -0.049
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.082
* scenario norway_3g:train per-session vs pensieve_ctrl13: won 9/19, median -0.012
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.349
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.116
* scenario norway_3g:ferry per-session vs pensieve_v12: won 10/21, median -0.012
* scenario norway_3g:ferry per-session vs pensieve_ctrl13: won 10/21, median -0.065
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.174
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.078
* scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.007
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.089
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.106
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.053
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.001
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 5/18, median -1.347
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.394
* scenario ireland_4g:static_A per-session vs bola: won 3/50, median -0.502
* scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.209
* scenario ireland_4g:static_A per-session vs robustmpc: won 13/50, median -0.234
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.113
* scenario ireland_4g:pedestrian_A per-session vs bola: won 55/114, median -0.060
* scenario belgium_4g:car: 14.032 vs best competitor 14.100
* scenario norway_3g:bus: 0.238 vs best competitor 0.274
* scenario norway_3g:train: -1.356 vs best competitor -1.244
* scenario norway_3g:ferry: -2.020 vs best competitor -2.003
* scenario norway_3g:metro: -5.980 vs best competitor -5.879
* scenario norway_3g:car: 0.177 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.257 vs best competitor 11.464
* scenario belgium_4g:foot: 12.424 vs best competitor 12.498
* scenario belgium_4g:train: 6.706 vs best competitor 8.808
* scenario norway_3g:tram: -0.936 vs best competitor -0.926
* scenario ireland_4g:pedestrian_B: 8.097 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.345 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.381 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.354 vs best competitor 0.596
* scenario ireland_4g:pedestrian_A: 2.415 vs best competitor 2.646
* secondary, significantly worse: switches vs dashjs_throughput: +4.231 (p 3.2e-120)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.808 (p 1.1e-05)
* secondary, significantly worse: switches vs hlsjs: +8.846 (p 9.5e-136)
* secondary, significantly worse: switches vs festive: +7.671 (p 3.4e-140)
* secondary, significantly worse: switches vs robustmpc: +3.923 (p 1.6e-99)
* secondary, significantly worse: switches vs pensieve_v12: +2.565 (p 1.1e-54)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.307 (p 3.3e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.173 (p 4.8e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.408 (p 2.5e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.497 (p 9.6e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.184 (p 2.4e-84)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.166 (p 6.2e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.151 (p 6.3e-43)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.287 (p 1.8e-85)
* secondary, significantly worse: oscillations vs hlsjs: +3.736 (p 2.2e-128)
* secondary, significantly worse: oscillations vs festive: +3.647 (p 1.2e-127)
* secondary, significantly worse: oscillations vs robustmpc: +2.686 (p 5.2e-102)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.572 (p 4.5e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.321 (p 1.3e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.787 (p 1.9e-123)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.420 (p 3.1e-74)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.247 (p 2e-102)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.124 (p 0.0041)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.395 (p 1.4e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.122 (p 1.5e-42)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.046 (p 6.7e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.108 (p 3.6e-42)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.097 (p 4e-36)
* secondary, significantly worse: log QoE vs bola: -0.117 (p 1.9e-22)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.039 (p 1.4e-07)
* secondary, significantly worse: log QoE vs robustmpc: -0.066 (p 5e-12)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.097 (p 0.38)

### all / rl_ad3: failed checks

* per-session hard vs bola: won 149/335, median -0.124, p 0.043
* scenario ireland_5g:static per-session vs dashjs_throughput: won 17/41, median -0.213
* scenario ireland_5g:static per-session vs hlsjs: won 15/41, median -0.250
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.029
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.393
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* scenario norway_3g:train: -1.371 vs best competitor -1.244
* scenario norway_3g:ferry: -2.022 vs best competitor -2.003
* scenario norway_3g:metro: -6.002 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* scenario belgium_4g:train: 7.417 vs best competitor 8.808
* scenario norway_3g:tram: -0.966 vs best competitor -0.926
* scenario ireland_4g:bus_A: 2.498 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.497 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.466 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.055 (p 0.0007)
* secondary, significantly worse: longest stall s vs bola: +0.189 (p 0.028)
* secondary, significantly worse: longest stall s vs festive: +0.358 (p 0.032)
* secondary, significantly worse: switches vs dashjs_throughput: +3.164 (p 3.5e-91)
* secondary, significantly worse: switches vs hlsjs: +7.779 (p 4.5e-133)
* secondary, significantly worse: switches vs festive: +6.604 (p 5e-140)
* secondary, significantly worse: switches vs robustmpc: +2.856 (p 2.2e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.498 (p 3.4e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.240 (p 2.2e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.125 (p 2.3e-55)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.361 (p 1.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.449 (p 8.9e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 2e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.118 (p 4.5e-48)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.104 (p 7.9e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.621 (p 5.1e-56)
* secondary, significantly worse: oscillations vs hlsjs: +3.071 (p 3.2e-121)
* secondary, significantly worse: oscillations vs festive: +2.982 (p 8e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.020 (p 3.1e-79)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.461 (p 6e-60)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.095 (p 2.5e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.922 (p 1.6e-64)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.070 (p 0.0032)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.086 (p 4.8e-29)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.072 (p 5e-26)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.026 (p 1.5e-11)
* secondary, significantly worse: log QoE vs bola: -0.046 (p 2.4e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.083 (p 0.66)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.011 (p 0.54)

### all / rl_ab6_ev48: failed checks

* mean easy vs bba0: tie (-0.267, p 0.22)
* per-session easy vs bba0: won 21/37, median +0.184, p 0.58
* mean easy vs pensieve_v12: tie (+0.770, p 0.11)
* per-session easy vs pensieve_v12: won 26/37, median +0.198, p 0.083
* mean easy vs pensieve_ctrl13: tie (+0.624, p 0.17)
* per-session easy vs pensieve_ctrl13: won 25/37, median +0.214, p 0.16
* mean hard vs bola: tie (+0.232, p 0.19)
* per-session hard vs bola: won 133/335, median -0.208, p 0.59
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.322
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.354
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.008
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 2/11, median -0.049
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* scenario norway_3g:train per-session vs festive: won 9/19, median -0.037
* scenario norway_3g:train per-session vs pensieve_ctrl13: won 9/19, median -0.012
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 18/37, median -0.009
* scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.410
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.116
* scenario norway_3g:ferry per-session vs pensieve_v12: won 10/21, median -0.012
* scenario norway_3g:ferry per-session vs pensieve_ctrl13: won 10/21, median -0.065
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.174
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.082
* scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.007
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.089
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.102
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.053
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.001
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 5/18, median -1.347
* scenario ireland_4g:bus_B per-session vs dashjs_throughput: won 6/12, median -0.171
* scenario ireland_4g:bus_B per-session vs bba0: won 6/12, median -0.062
* scenario ireland_4g:car_B per-session vs bba0: won 35/75, median -0.102
* scenario ireland_4g:car_B per-session vs pensieve_ctrl13: won 37/75, median -0.102
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.333
* scenario ireland_4g:static_A per-session vs bola: won 3/50, median -0.502
* scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.209
* scenario ireland_4g:static_A per-session vs robustmpc: won 13/50, median -0.234
* scenario ireland_4g:pedestrian_A per-session vs bola: won 55/114, median -0.058
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.003
* scenario belgium_4g:car: 14.032 vs best competitor 14.100
* scenario norway_3g:bus: 0.238 vs best competitor 0.274
* scenario norway_3g:train: -1.251 vs best competitor -1.244
* scenario norway_3g:ferry: -2.020 vs best competitor -2.003
* scenario norway_3g:metro: -5.980 vs best competitor -5.879
* scenario norway_3g:car: 0.177 vs best competitor 0.588
* scenario belgium_4g:bicycle: 10.907 vs best competitor 11.464
* scenario belgium_4g:foot: 12.391 vs best competitor 12.498
* scenario belgium_4g:train: 6.547 vs best competitor 8.808
* scenario norway_3g:tram: -0.934 vs best competitor -0.926
* scenario ireland_4g:pedestrian_B: 8.100 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.312 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.381 vs best competitor 1.853
* secondary, significantly worse: switches vs dashjs_throughput: +3.919 (p 1.4e-113)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.496 (p 0.0049)
* secondary, significantly worse: switches vs hlsjs: +8.535 (p 9.7e-136)
* secondary, significantly worse: switches vs festive: +7.359 (p 4.8e-140)
* secondary, significantly worse: switches vs robustmpc: +3.611 (p 1.4e-94)
* secondary, significantly worse: switches vs pensieve_v12: +2.254 (p 3.8e-46)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.995 (p 8.9e-39)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.149 (p 5.9e-62)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.384 (p 2.6e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.473 (p 1.1e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.160 (p 5.7e-76)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.142 (p 7.5e-52)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.128 (p 1.4e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.093 (p 3e-77)
* secondary, significantly worse: oscillations vs hlsjs: +3.543 (p 2.9e-128)
* secondary, significantly worse: oscillations vs festive: +3.454 (p 1.5e-127)
* secondary, significantly worse: oscillations vs robustmpc: +2.493 (p 5.9e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.379 (p 1.6e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.127 (p 0.0016)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.867 (p 4.7e-125)
* secondary, significantly worse: bitrate Mb/s vs bola: -0.061 (p 1.3e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.501 (p 2.8e-83)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.328 (p 1.6e-106)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.204 (p 0.04)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.476 (p 4.3e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.125 (p 7.3e-44)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.050 (p 4.8e-10)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.111 (p 3.8e-43)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.086 (p 3.3e-35)
* secondary, significantly worse: log QoE vs bola: -0.106 (p 1.1e-22)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.028 (p 1.2e-07)
* secondary, significantly worse: log QoE vs robustmpc: -0.055 (p 2.6e-12)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| ab4 | 3.978 | 11.588 | 5.466 | 1.163 | 8/10 | 3 | 39 | 3 |
| open | 3.933 | 11.204 | 5.530 | 1.009 | 7/10 | 10 | 32 | 3 |
| rl | 3.928 | 11.204 | 5.525 | 1.003 | 7/10 | 10 | 33 | 2 |
| rl_ab4 | 3.923 | 11.172 | 5.548 | 0.962 | 7/10 | 12 | 30 | 5 |
| rl_ab6 | 3.812 | 10.837 | 5.408 | 0.915 | 6/10 | 15 | 28 | 7 |
| rl_ab8 | 3.652 | 10.562 | 5.161 | 0.882 | 7/10 | 15 | 26 | 5 |
| rl_ev48 | 3.518 | 10.027 | 5.010 | 0.816 | 5/10 | 24 | 31 | 5 |
| rl_ad3 | 3.921 | 11.146 | 5.429 | 1.122 | 7/10 | 11 | 27 | 7 |
| rl_ab6_ev48 | 3.593 | 10.030 | 5.025 | 0.979 | 7/10 | 26 | 30 | 4 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ab4 | open | rl | rl_ab4 | rl_ab6 | rl_ab8 | rl_ev48 | rl_ad3 | rl_ab6_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 5.957 | 4.667 | 4.696 | 4.242 | 4.174 | 3.938 | 3.663 | 3.966 | 3.213 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.903 | 0.636 | 0.651 | 0.598 | 0.563 | 0.510 | 0.458 | 0.573 | 0.439 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.539 | 0.315 | 0.325 | 0.325 | 0.292 | 0.237 | 0.192 | 0.303 | 0.186 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 4.715 | 3.659 | 3.647 | 3.377 | 3.330 | 3.118 | 2.828 | 3.255 | 2.641 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 10.927 | 10.690 | 10.986 | 10.637 | 10.436 | 9.910 | 11.600 | 10.351 | 11.247 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.713 | 0.622 | 0.626 | 0.594 | 0.580 | 0.545 | 0.635 | 0.576 | 0.604 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.834 | 3.322 | 3.510 | 3.346 | 3.219 | 2.827 | 3.802 | 3.114 | 3.585 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 7.133 | 6.575 | 6.583 | 6.398 | 6.251 | 5.979 | 5.845 | 6.288 | 5.742 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.026 | 2.956 | 2.955 | 2.934 | 2.926 | 2.926 | 2.890 | 2.931 | 2.885 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -1.209 | -0.359 | -0.384 | -0.075 | -0.138 | -0.135 | -0.077 | 0.115 | 0.309 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.271 | 2.175 | 2.183 | 2.182 | 2.169 | 2.157 | 2.101 | 2.187 | 2.118 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.265 | 3.311 | 3.303 | 3.329 | 3.232 | 3.106 | 2.883 | 3.345 | 2.988 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.839 | 2.067 | 2.051 | 2.141 | 2.073 | 2.015 | 1.613 | 2.193 | 1.779 |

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

### irish4g / ab4: failed checks

* mean hard vs bola: tie (+0.305, p 0.1)
* scenario ireland_4g:train_B: -0.225 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.190 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.065 (p 1.4e-26)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.153 (p 0.00065)
* secondary, significantly worse: rebuffer s vs festive: +1.968 (p 2.6e-21)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.145 (p 1.4e-28)
* secondary, significantly worse: stall events vs bola: +0.280 (p 2.3e-19)
* secondary, significantly worse: stall events vs festive: +0.231 (p 2.7e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.337 (p 5.7e-24)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 3.1e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.3e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 3.9e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.8e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.4e-28)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.147 (p 5e-11)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.090 (p 2.7e-05)
* secondary, significantly worse: longest stall s vs bola: +1.785 (p 7.9e-27)
* secondary, significantly worse: longest stall s vs festive: +1.941 (p 2.3e-23)
* secondary, significantly worse: switches vs dashjs_throughput: +3.412 (p 3e-62)
* secondary, significantly worse: switches vs hlsjs: +8.649 (p 1.1e-89)
* secondary, significantly worse: switches vs festive: +7.522 (p 1.4e-94)
* secondary, significantly worse: switches vs robustmpc: +3.264 (p 6.3e-47)
* secondary, significantly worse: switches vs pensieve_v12: +2.161 (p 2.4e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.556 (p 1.1e-39)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.268 (p 8.5e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.561 (p 1.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.658 (p 2.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.282 (p 9.7e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.286 (p 3e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.300 (p 1.5e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.131 (p 1.4e-51)
* secondary, significantly worse: oscillations vs hlsjs: +3.715 (p 2.8e-83)
* secondary, significantly worse: oscillations vs festive: +3.644 (p 6e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.647 (p 1.2e-65)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.768 (p 2.9e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.853 (p 7e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.216 (p 1.9e-06)
* secondary, significantly worse: QoE mu 50 vs bola: -0.586 (p 3.3e-05)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.200 (p 8.6e-12)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.028 (p 0.011)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.034 (p 0.5)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.025 (p 0.064)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.28)

### irish4g / open: failed checks

* mean hard vs bola: tie (+0.151, p 0.59)
* per-session hard vs bola: won 114/241, median -0.082, p 0.012
* mean hard vs robustmpc: tie (+0.337, p 0.21)
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.388
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.147
* scenario ireland_4g:static_A per-session vs robustmpc: won 18/50, median -0.131
* scenario ireland_4g:bus_A: 2.454 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.498 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.395 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.775 (p 0.0058)
* secondary, significantly worse: rebuffer s vs festive: +0.678 (p 0.021)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.855 (p 0.014)
* secondary, significantly worse: stall events vs robustmpc: +0.069 (p 0.02)
* secondary, significantly worse: sessions with a stall vs bola: +0.046 (p 0.016)
* secondary, significantly worse: sessions with a stall vs festive: +0.120 (p 9.9e-09)
* secondary, significantly worse: longest stall s vs bola: +0.729 (p 6.6e-05)
* secondary, significantly worse: longest stall s vs festive: +0.885 (p 8e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.175 (p 2e-63)
* secondary, significantly worse: switches vs hlsjs: +8.412 (p 1.8e-90)
* secondary, significantly worse: switches vs festive: +7.285 (p 5e-95)
* secondary, significantly worse: switches vs robustmpc: +3.027 (p 6.7e-50)
* secondary, significantly worse: switches vs pensieve_v12: +1.924 (p 1.2e-22)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.319 (p 2.5e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.176 (p 2.5e-52)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.470 (p 7.3e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.567 (p 8.1e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.191 (p 1.3e-57)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.195 (p 1.6e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.209 (p 1.2e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.619 (p 1e-39)
* secondary, significantly worse: oscillations vs hlsjs: +3.203 (p 1.1e-83)
* secondary, significantly worse: oscillations vs festive: +3.132 (p 1.1e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.136 (p 1.7e-59)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.256 (p 0.0061)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.341 (p 9.8e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.252 (p 8e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.774 (p 9.7e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.095 (p 5.8e-26)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.020 (p 0.02)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.084 (p 4.9e-25)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.009 (p 0.0083)
* secondary, worse mean (n.s.): stall events vs bola: +0.012 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.032 (p 0.075)
* secondary, worse mean (n.s.): log QoE vs bola: -0.038 (p 0.52)

### irish4g / rl: failed checks

* mean hard vs bola: tie (+0.146, p 0.6)
* per-session hard vs bola: won 114/241, median -0.066, p 0.014
* mean hard vs robustmpc: tie (+0.332, p 0.22)
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.115
* scenario ireland_4g:bus_A: 2.455 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.508 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.403 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.803 (p 0.0027)
* secondary, significantly worse: rebuffer s vs festive: +0.706 (p 0.014)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.883 (p 0.0055)
* secondary, significantly worse: stall events vs robustmpc: +0.085 (p 0.0043)
* secondary, significantly worse: sessions with a stall vs bola: +0.056 (p 0.0027)
* secondary, significantly worse: sessions with a stall vs festive: +0.131 (p 2.9e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.042 (p 0.019)
* secondary, significantly worse: longest stall s vs bola: +0.718 (p 6.9e-05)
* secondary, significantly worse: longest stall s vs festive: +0.873 (p 8.7e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.471 (p 2.7e-69)
* secondary, significantly worse: switches vs hlsjs: +8.708 (p 9e-91)
* secondary, significantly worse: switches vs festive: +7.581 (p 3.9e-95)
* secondary, significantly worse: switches vs robustmpc: +3.324 (p 1.1e-53)
* secondary, significantly worse: switches vs pensieve_v12: +2.220 (p 5.5e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.615 (p 7.2e-44)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.180 (p 2.4e-55)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.473 (p 5.3e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.571 (p 5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.195 (p 8.7e-60)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.199 (p 2.2e-57)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.213 (p 1.8e-59)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.807 (p 7.4e-44)
* secondary, significantly worse: oscillations vs hlsjs: +3.392 (p 2.6e-84)
* secondary, significantly worse: oscillations vs festive: +3.320 (p 2.9e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.324 (p 5.3e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.444 (p 8e-05)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.529 (p 1.7e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.244 (p 6.9e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.765 (p 2.5e-29)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.096 (p 1.7e-26)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.021 (p 0.013)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.085 (p 9.5e-26)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.001 (p 0.04)
* secondary, worse mean (n.s.): stall events vs bola: +0.027 (p 0.12)
* secondary, worse mean (n.s.): log QoE vs bola: -0.030 (p 0.92)

### irish4g / rl_ab4: failed checks

* mean easy vs bba0: tie (+0.543, p 0.054)
* per-session easy vs bba0: won 18/26, median +0.459, p 0.077
* mean hard vs bola: tie (+0.104, p 0.71)
* per-session hard vs bola: won 112/241, median -0.104, p 0.065
* mean hard vs robustmpc: tie (+0.291, p 0.28)
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.223
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* scenario ireland_4g:bus_A: 2.556 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.508 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.425 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs bola: +0.056 (p 0.0027)
* secondary, significantly worse: sessions with a stall vs festive: +0.131 (p 2.9e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.042 (p 0.019)
* secondary, significantly worse: longest stall s vs bola: +0.447 (p 0.0014)
* secondary, significantly worse: longest stall s vs festive: +0.603 (p 0.0012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.122 (p 3.6e-61)
* secondary, significantly worse: switches vs hlsjs: +8.359 (p 1.1e-90)
* secondary, significantly worse: switches vs festive: +7.232 (p 3.8e-95)
* secondary, significantly worse: switches vs robustmpc: +2.975 (p 1.9e-47)
* secondary, significantly worse: switches vs pensieve_v12: +1.871 (p 1.2e-21)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.266 (p 2.6e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.148 (p 8.4e-42)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.442 (p 5.7e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.539 (p 5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.163 (p 1.5e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.167 (p 2.7e-45)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.181 (p 9.9e-48)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.642 (p 1.9e-39)
* secondary, significantly worse: oscillations vs hlsjs: +3.227 (p 5.2e-84)
* secondary, significantly worse: oscillations vs festive: +3.156 (p 4.3e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.159 (p 1.8e-59)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.280 (p 0.014)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.364 (p 1.7e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.430 (p 3.7e-35)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.011 (p 0.0061)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.951 (p 4e-38)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.117 (p 2e-30)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.042 (p 0.0001)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.106 (p 7e-30)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.002 (p 0.0011)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.350 (p 0.11)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.252 (p 0.099)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.429 (p 0.21)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.032 (p 0.25)
* secondary, worse mean (n.s.): log QoE vs bola: -0.032 (p 0.23)

### irish4g / rl_ab6: failed checks

* mean easy vs bba0: tie (+0.208, p 0.42)
* per-session easy vs bba0: won 17/26, median +0.265, p 0.45
* mean hard vs bola: tie (+0.058, p 0.84)
* per-session hard vs bola: won 110/241, median -0.118, p 0.26
* mean hard vs robustmpc: tie (+0.244, p 0.38)
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.155
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.223
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.108
* scenario ireland_4g:pedestrian_B: 9.143 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.544 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.509 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.389 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.097 (p 9.9e-07)
* secondary, significantly worse: longest stall s vs bola: +0.400 (p 0.023)
* secondary, significantly worse: longest stall s vs festive: +0.556 (p 0.0075)
* secondary, significantly worse: switches vs dashjs_throughput: +2.920 (p 2.3e-56)
* secondary, significantly worse: switches vs hlsjs: +8.158 (p 7.8e-91)
* secondary, significantly worse: switches vs festive: +7.031 (p 7.9e-95)
* secondary, significantly worse: switches vs robustmpc: +2.773 (p 2.4e-43)
* secondary, significantly worse: switches vs pensieve_v12: +1.669 (p 1.4e-17)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.064 (p 2.4e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 1.1e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.428 (p 6e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.525 (p 5.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.149 (p 2e-49)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.153 (p 7.7e-40)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.167 (p 6e-43)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.515 (p 2.8e-35)
* secondary, significantly worse: oscillations vs hlsjs: +3.100 (p 1.6e-83)
* secondary, significantly worse: oscillations vs festive: +3.029 (p 1.6e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.032 (p 9e-56)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.237 (p 0.0014)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.577 (p 1.4e-50)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.157 (p 2.1e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.098 (p 5.8e-48)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.125 (p 9.9e-34)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.049 (p 2.8e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.114 (p 1e-34)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.015 (p 4.6e-06)
* secondary, significantly worse: log QoE vs bola: -0.044 (p 0.037)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.282 (p 0.72)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.184 (p 0.44)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.361 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.008 (p 0.65)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.153 (p 0.16)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.092 (p 0.053)

### irish4g / rl_ab8: failed checks

* mean easy vs bba0: tie (-0.067, p 0.84)
* per-session easy vs bba0: won 15/26, median +0.265, p 0.85
* mean hard vs bola: tie (+0.025, p 0.93)
* per-session hard vs bola: won 101/241, median -0.167, p 0.74
* mean hard vs robustmpc: tie (+0.211, p 0.45)
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.869
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.230
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.133
* scenario ireland_4g:static_A per-session vs robustmpc: won 20/50, median -0.094
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.108
* scenario ireland_4g:train_A per-session vs bola: won 18/42, median -0.072
* scenario ireland_4g:pedestrian_B: 8.746 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.524 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.503 vs best competitor 1.853
* secondary, significantly worse: rebuffer s vs robustmpc: +0.126 (p 0.013)
* secondary, significantly worse: sessions with a stall vs festive: +0.042 (p 0.022)
* secondary, significantly worse: switches vs dashjs_throughput: +2.395 (p 2.6e-45)
* secondary, significantly worse: switches vs hlsjs: +7.632 (p 3e-91)
* secondary, significantly worse: switches vs festive: +6.505 (p 2.6e-94)
* secondary, significantly worse: switches vs robustmpc: +2.247 (p 2.7e-33)
* secondary, significantly worse: switches vs pensieve_v12: +1.144 (p 1e-09)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.539 (p 3.1e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.100 (p 3.4e-23)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.393 (p 3e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.491 (p 9.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.115 (p 1.2e-36)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.118 (p 1.2e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.132 (p 1.4e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.124 (p 2.5e-23)
* secondary, significantly worse: oscillations vs hlsjs: +2.708 (p 4.8e-79)
* secondary, significantly worse: oscillations vs festive: +2.637 (p 6.5e-79)
* secondary, significantly worse: oscillations vs robustmpc: +1.641 (p 7.3e-44)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.849 (p 5e-77)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.429 (p 7.2e-40)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.370 (p 1.2e-67)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.125 (p 1.1e-32)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.049 (p 3.6e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.114 (p 3.7e-35)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.027 (p 4e-10)
* secondary, significantly worse: log QoE vs bola: -0.057 (p 0.0014)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.046 (p 0.07)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.188 (p 0.6)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.344 (p 0.17)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.364 (p 0.14)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.005 (p 0.73)

### irish4g / rl_ev48: failed checks

* mean easy vs dashjs_throughput: tie (+0.210, p 0.14)
* per-session easy vs dashjs_throughput: won 16/26, median +0.258, p 0.18
* mean easy vs bba0: WORSE (-0.601, p 0.042)
* per-session easy vs bba0: won 13/26, median -0.112, p 0.1
* per-session easy vs hlsjs: won 14/26, median +0.577, p 0.11
* mean easy vs pensieve_v12: tie (+1.059, p 0.12)
* per-session easy vs pensieve_v12: won 18/26, median +0.381, p 0.12
* mean easy vs pensieve_ctrl13: tie (+0.861, p 0.18)
* per-session easy vs pensieve_ctrl13: won 17/26, median +0.352, p 0.24
* mean hard vs bola: tie (-0.041, p 0.88)
* per-session hard vs bola: won 90/241, median -0.247, p 0.12
* mean hard vs robustmpc: tie (+0.145, p 0.61)
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 5/18, median -1.347
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.394
* scenario ireland_4g:static_A per-session vs bola: won 3/50, median -0.502
* scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.209
* scenario ireland_4g:static_A per-session vs robustmpc: won 13/50, median -0.234
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.113
* scenario ireland_4g:pedestrian_A per-session vs bola: won 55/114, median -0.060
* scenario ireland_4g:pedestrian_B: 8.097 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.345 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.381 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.354 vs best competitor 0.596
* scenario ireland_4g:pedestrian_A: 2.415 vs best competitor 2.646
* secondary, significantly worse: switches vs dashjs_throughput: +4.085 (p 4.8e-82)
* secondary, significantly worse: switches vs hlsjs: +9.322 (p 2.9e-93)
* secondary, significantly worse: switches vs festive: +8.195 (p 2.3e-95)
* secondary, significantly worse: switches vs robustmpc: +3.937 (p 7.6e-71)
* secondary, significantly worse: switches vs pensieve_v12: +2.834 (p 1.4e-42)
* secondary, significantly worse: switches vs pensieve_ctrl13: +3.229 (p 5.8e-56)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.190 (p 7e-50)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.483 (p 3.8e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.580 (p 8.2e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.204 (p 2.8e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.208 (p 6.5e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.222 (p 1.6e-54)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.098 (p 1.2e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.683 (p 9.5e-89)
* secondary, significantly worse: oscillations vs festive: +3.612 (p 1.3e-88)
* secondary, significantly worse: oscillations vs robustmpc: +2.615 (p 1.6e-71)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.736 (p 2.1e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.820 (p 4.2e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.982 (p 1.4e-93)
* secondary, significantly worse: bitrate Mb/s vs bola: -0.049 (p 0.00056)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.563 (p 3.7e-66)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.503 (p 3.7e-74)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.498 (p 6.7e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.161 (p 9.1e-43)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.085 (p 2.4e-19)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.150 (p 8.4e-46)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.083 (p 7.1e-23)
* secondary, significantly worse: log QoE vs bola: -0.113 (p 1.8e-13)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.025 (p 0.0012)
* secondary, significantly worse: log QoE vs robustmpc: -0.061 (p 9.3e-07)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.254 (p 0.008)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.054 (p 0.32)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.249 (p 0.082)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_v12: -0.102 (p 0.17)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.030 (p 0.094)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs robustmpc: -0.002 (p 0.26)

### irish4g / rl_ad3: failed checks

* mean easy vs bba0: tie (+0.517, p 0.065)
* per-session easy vs bba0: won 18/26, median +0.408, p 0.11
* mean hard vs bola: tie (+0.264, p 0.065)
* per-session hard vs bola: won 107/241, median -0.145, p 0.28
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.393
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* scenario ireland_4g:bus_A: 2.498 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.497 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.466 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.108 (p 1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.326 (p 0.0048)
* secondary, significantly worse: longest stall s vs festive: +0.481 (p 0.0024)
* secondary, significantly worse: switches vs dashjs_throughput: +2.836 (p 8.3e-57)
* secondary, significantly worse: switches vs hlsjs: +8.073 (p 7.2e-91)
* secondary, significantly worse: switches vs festive: +6.946 (p 5.6e-95)
* secondary, significantly worse: switches vs robustmpc: +2.688 (p 2.9e-43)
* secondary, significantly worse: switches vs pensieve_v12: +1.585 (p 1.2e-16)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.980 (p 1.3e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.130 (p 3.1e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.424 (p 6.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.521 (p 5.1e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.145 (p 2.6e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.149 (p 5.3e-39)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.163 (p 4e-41)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.410 (p 7.9e-33)
* secondary, significantly worse: oscillations vs hlsjs: +2.995 (p 1.3e-82)
* secondary, significantly worse: oscillations vs festive: +2.924 (p 1.3e-82)
* secondary, significantly worse: oscillations vs robustmpc: +1.927 (p 8e-53)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.132 (p 0.018)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.539 (p 8.4e-44)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.120 (p 7.9e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.060 (p 3.7e-43)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.055 (p 0.008)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.120 (p 3.2e-31)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.045 (p 1.5e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.109 (p 2.6e-31)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.074 (p 0.36)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.154 (p 0.48)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.94)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.034 (p 0.069)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.020 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.047 (p 0.66)
* secondary, worse mean (n.s.): log QoE vs bola: -0.027 (p 0.068)

### irish4g / rl_ab6_ev48: failed checks

* mean easy vs dashjs_throughput: tie (+0.213, p 0.14)
* per-session easy vs dashjs_throughput: won 16/26, median +0.258, p 0.18
* mean easy vs bba0: WORSE (-0.599, p 0.043)
* per-session easy vs bba0: won 13/26, median -0.112, p 0.1
* per-session easy vs hlsjs: won 14/26, median +0.577, p 0.11
* mean easy vs pensieve_v12: tie (+1.061, p 0.12)
* per-session easy vs pensieve_v12: won 18/26, median +0.381, p 0.12
* mean easy vs pensieve_ctrl13: tie (+0.863, p 0.18)
* per-session easy vs pensieve_ctrl13: won 17/26, median +0.352, p 0.24
* mean hard vs bola: tie (+0.121, p 0.61)
* per-session hard vs bola: won 90/241, median -0.247, p 0.1
* mean hard vs robustmpc: tie (+0.307, p 0.19)
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 5/18, median -1.347
* scenario ireland_4g:bus_B per-session vs dashjs_throughput: won 6/12, median -0.171
* scenario ireland_4g:bus_B per-session vs bba0: won 6/12, median -0.062
* scenario ireland_4g:car_B per-session vs bba0: won 35/75, median -0.102
* scenario ireland_4g:car_B per-session vs pensieve_ctrl13: won 37/75, median -0.102
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.333
* scenario ireland_4g:static_A per-session vs bola: won 3/50, median -0.502
* scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.209
* scenario ireland_4g:static_A per-session vs robustmpc: won 13/50, median -0.234
* scenario ireland_4g:pedestrian_A per-session vs bola: won 55/114, median -0.058
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.003
* scenario ireland_4g:pedestrian_B: 8.100 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.312 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.381 vs best competitor 1.853
* secondary, significantly worse: switches vs dashjs_throughput: +3.732 (p 5.5e-77)
* secondary, significantly worse: switches vs hlsjs: +8.969 (p 2.8e-93)
* secondary, significantly worse: switches vs festive: +7.842 (p 2.3e-95)
* secondary, significantly worse: switches vs robustmpc: +3.585 (p 9.3e-67)
* secondary, significantly worse: switches vs pensieve_v12: +2.481 (p 1e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.876 (p 3.1e-50)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.159 (p 1.7e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.452 (p 3.9e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.550 (p 8.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.174 (p 1e-56)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.177 (p 9.9e-43)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.192 (p 8.9e-45)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.881 (p 1.5e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.466 (p 8.3e-89)
* secondary, significantly worse: oscillations vs festive: +3.395 (p 1.1e-88)
* secondary, significantly worse: oscillations vs robustmpc: +2.398 (p 1.5e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.519 (p 3.9e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.603 (p 1.3e-09)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -1.085 (p 6e-94)
* secondary, significantly worse: bitrate Mb/s vs bola: -0.152 (p 3.1e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.666 (p 5.8e-72)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.606 (p 2.1e-77)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.601 (p 3.1e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.166 (p 2e-44)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.091 (p 7e-21)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.155 (p 3.8e-46)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.066 (p 4.1e-22)
* secondary, significantly worse: log QoE vs bola: -0.095 (p 1.7e-13)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.008 (p 0.0012)
* secondary, significantly worse: log QoE vs robustmpc: -0.044 (p 5.2e-07)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_v12: -0.205 (p 0.59)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.035 (p 0.054)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs robustmpc: -0.007 (p 0.13)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.088 (p 0.076)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| ab4 | 3.304 | 14.523 | 3.800 | 1.021 | 12/14 | 2 | 18 | 10 |
| open | 3.232 | 14.452 | 3.706 | 0.992 | 10/14 | 22 | 17 | 3 |
| rl | 3.179 | 14.452 | 3.684 | 0.873 | 8/14 | 23 | 19 | 8 |
| rl_ab4 | 3.142 | 14.452 | 3.654 | 0.817 | 7/14 | 24 | 20 | 5 |
| rl_ab6 | 3.128 | 14.452 | 3.629 | 0.821 | 6/14 | 24 | 20 | 7 |
| rl_ab8 | 2.987 | 14.355 | 3.507 | 0.639 | 6/14 | 33 | 24 | 4 |
| rl_ev48 | 2.972 | 14.088 | 3.516 | 0.606 | 4/14 | 43 | 27 | 5 |
| rl_ad3 | 2.986 | 14.452 | 3.506 | 0.626 | 7/14 | 26 | 23 | 4 |
| rl_ab6_ev48 | 2.955 | 14.088 | 3.498 | 0.589 | 4/14 | 44 | 26 | 5 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ab4 | open | rl | rl_ab4 | rl_ab6 | rl_ab8 | rl_ev48 | rl_ad3 | rl_ab6_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.234 | 2.707 | 2.977 | 2.943 | 2.846 | 2.869 | 2.621 | 2.910 | 2.596 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.720 | 0.519 | 0.609 | 0.588 | 0.571 | 0.540 | 0.526 | 0.564 | 0.516 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.322 | 0.208 | 0.253 | 0.253 | 0.242 | 0.218 | 0.194 | 0.232 | 0.190 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.416 | 3.234 | 3.348 | 3.384 | 3.276 | 3.353 | 3.051 | 3.375 | 3.039 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.197 | 6.761 | 9.391 | 9.284 | 9.131 | 9.083 | 10.069 | 9.374 | 9.841 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.351 | 0.306 | 0.332 | 0.324 | 0.315 | 0.316 | 0.365 | 0.341 | 0.355 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.616 | 2.076 | 3.464 | 3.377 | 3.301 | 3.273 | 3.941 | 3.322 | 3.796 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.357 | 5.068 | 5.129 | 5.073 | 5.018 | 4.885 | 4.838 | 4.923 | 4.803 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.644 | 2.620 | 2.614 | 2.608 | 2.601 | 2.602 | 2.581 | 2.607 | 2.581 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.312 | -0.018 | -0.258 | -0.272 | -0.219 | -0.376 | -0.219 | -0.405 | -0.219 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.635 | 1.444 | 1.499 | 1.493 | 1.491 | 1.476 | 1.439 | 1.479 | 1.438 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.954 | 2.926 | 2.847 | 2.818 | 2.812 | 2.671 | 2.607 | 2.645 | 2.600 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.252 | 2.314 | 2.182 | 2.169 | 2.182 | 2.040 | 1.877 | 1.963 | 1.889 |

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

### v3pool / ab4: failed checks

* scenario norway_3g:train: -1.491 vs best competitor -1.244
* scenario belgium_4g:train: 8.711 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.083 (p 0.00077)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.052 (p 0.026)
* secondary, significantly worse: switches vs dashjs_throughput: +3.657 (p 2.6e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.076 (p 0.0032)
* secondary, significantly worse: switches vs hlsjs: +7.003 (p 5.7e-40)
* secondary, significantly worse: switches vs festive: +5.730 (p 1.4e-42)
* secondary, significantly worse: switches vs robustmpc: +3.021 (p 1.2e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.145 (p 4e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.125 (p 2e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.242 (p 7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.312 (p 9.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.128 (p 2.6e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.066 (p 2.5e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.346 (p 3.6e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.519 (p 1.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.394 (p 2.1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.505 (p 1.7e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.205 (p 3.2e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.261 (p 0.65)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.052 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.148 (p 0.82)
* secondary, worse mean (n.s.): switches vs bola: +0.163 (p 0.38)
* secondary, worse mean (n.s.): oscillations vs bola: +0.045 (p 0.42)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.232 (p 0.21)

### v3pool / open: failed checks

* per-session medium vs pensieve_ctrl13: won 84/184, median -0.012, p 0.35
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.092
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.045
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.245
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.149
* scenario norway_3g:metro per-session vs pensieve_v12: won 4/14, median -0.047
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 2/14, median -0.112
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.163
* scenario norway_3g:tram per-session vs festive: won 33/107, median -0.098
* scenario norway_3g:tram per-session vs robustmpc: won 49/107, median -0.031
* scenario norway_3g:tram per-session vs pensieve_v12: won 43/107, median -0.008
* scenario norway_3g:tram per-session vs pensieve_ctrl13: won 31/107, median -0.029
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario norway_3g:car: 0.183 vs best competitor 0.588
* scenario belgium_4g:train: 8.131 vs best competitor 8.808
* scenario norway_3g:tram: -0.958 vs best competitor -0.926
* secondary, significantly worse: switches vs dashjs_throughput: +1.221 (p 3.6e-09)
* secondary, significantly worse: switches vs hlsjs: +4.567 (p 3.2e-37)
* secondary, significantly worse: switches vs festive: +3.294 (p 7.8e-33)
* secondary, significantly worse: switches vs robustmpc: +0.585 (p 0.015)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.080 (p 8.7e-06)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.197 (p 2e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.267 (p 5.1e-35)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.806 (p 1.3e-09)
* secondary, significantly worse: oscillations vs hlsjs: +1.979 (p 6.1e-35)
* secondary, significantly worse: oscillations vs festive: +1.855 (p 1.4e-31)
* secondary, significantly worse: oscillations vs robustmpc: +0.965 (p 1.5e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.158 (p 1.6e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.494 (p 3.9e-17)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.120 (p 1.5e-12)
* secondary, significantly worse: log QoE vs bola: -0.122 (p 6.9e-08)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.064 (p 0.00015)
* secondary, significantly worse: log QoE vs robustmpc: -0.071 (p 7.8e-05)
* secondary, worse mean (n.s.): smoothness penalty vs robustmpc: +0.084 (p 0.08)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_v12: +0.021 (p 0.64)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.22)

### v3pool / rl: failed checks

* per-session hard vs bola: won 45/94, median -0.104, p 0.014
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.071
* scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.037
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* scenario norway_3g:train: -1.371 vs best competitor -1.244
* scenario norway_3g:ferry: -2.024 vs best competitor -2.003
* scenario norway_3g:metro: -6.001 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:train: 8.131 vs best competitor 8.808
* scenario norway_3g:tram: -0.966 vs best competitor -0.926
* secondary, significantly worse: switches vs dashjs_throughput: +3.851 (p 1.1e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.270 (p 0.00088)
* secondary, significantly worse: switches vs hlsjs: +7.197 (p 3.5e-41)
* secondary, significantly worse: switches vs festive: +5.924 (p 2e-44)
* secondary, significantly worse: switches vs robustmpc: +3.215 (p 5.7e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.339 (p 1.8e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.106 (p 2.2e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.223 (p 2.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.293 (p 1.4e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.110 (p 5.6e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.047 (p 1.6e-11)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.194 (p 3e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.367 (p 1.5e-38)
* secondary, significantly worse: oscillations vs festive: +3.242 (p 5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.353 (p 2.1e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.097 (p 3.4e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.433 (p 2.9e-15)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.065 (p 7e-07)
* secondary, significantly worse: log QoE vs bola: -0.066 (p 0.00073)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.004 (p 0.13)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.53)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.080 (p 0.47)
* secondary, worse mean (n.s.): switches vs bola: +0.356 (p 0.18)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.080 (p 0.37)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.069)
* secondary, worse mean (n.s.): log QoE vs dashjs_dynamic: -0.009 (p 0.17)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.015 (p 0.11)

### v3pool / rl_ab4: failed checks

* per-session hard vs bola: won 45/94, median -0.067, p 0.019
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.037
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* scenario norway_3g:train: -1.373 vs best competitor -1.244
* scenario norway_3g:ferry: -2.023 vs best competitor -2.003
* scenario norway_3g:metro: -6.002 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* scenario belgium_4g:train: 8.080 vs best competitor 8.808
* scenario norway_3g:tram: -0.966 vs best competitor -0.926
* secondary, significantly worse: switches vs dashjs_throughput: +3.744 (p 2.5e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.163 (p 0.0018)
* secondary, significantly worse: switches vs hlsjs: +7.090 (p 3.4e-41)
* secondary, significantly worse: switches vs festive: +5.817 (p 1.2e-44)
* secondary, significantly worse: switches vs robustmpc: +3.107 (p 6.9e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.232 (p 1e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.098 (p 2.6e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.215 (p 2.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.285 (p 1.4e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.102 (p 2.3e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.039 (p 1.6e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.107 (p 2e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.280 (p 1.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.156 (p 3.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.266 (p 2.1e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.153 (p 2.4e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.489 (p 1.6e-17)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.048)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.071 (p 5.6e-08)
* secondary, significantly worse: log QoE vs bola: -0.072 (p 0.00019)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.116 (p 0.49)
* secondary, worse mean (n.s.): switches vs bola: +0.249 (p 0.26)
* secondary, worse mean (n.s.): log QoE vs dashjs_dynamic: -0.015 (p 0.071)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.021 (p 0.068)

### v3pool / rl_ab6: failed checks

* per-session hard vs bola: won 46/94, median -0.067, p 0.024
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.016
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 9/19, median -0.033
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.180
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 26/107, median -0.086
* scenario norway_3g:tram per-session vs festive: won 44/107, median -0.029
* scenario norway_3g:bus: 0.260 vs best competitor 0.274
* scenario norway_3g:train: -1.267 vs best competitor -1.244
* scenario norway_3g:ferry: -2.030 vs best competitor -2.003
* scenario norway_3g:metro: -6.001 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* scenario belgium_4g:train: 7.107 vs best competitor 8.808
* scenario norway_3g:tram: -0.956 vs best competitor -0.926
* secondary, significantly worse: switches vs dashjs_throughput: +3.592 (p 1.2e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.010 (p 0.0054)
* secondary, significantly worse: switches vs hlsjs: +6.938 (p 5.1e-41)
* secondary, significantly worse: switches vs festive: +5.664 (p 1.9e-44)
* secondary, significantly worse: switches vs robustmpc: +2.955 (p 8.8e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.080 (p 1.4e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.089 (p 1.4e-25)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.206 (p 2.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.276 (p 1.5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.093 (p 9.8e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.030 (p 1.3e-09)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.031 (p 7.2e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.204 (p 1.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.080 (p 5.4e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.190 (p 1.2e-26)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.208 (p 5.1e-19)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.544 (p 2.6e-20)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.022 (p 0.043)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.073 (p 6.9e-08)
* secondary, significantly worse: log QoE vs bola: -0.074 (p 0.00011)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.003 (p 0.9)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.008 (p 0.12)
* secondary, worse mean (n.s.): switches vs bola: +0.097 (p 0.43)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.005 (p 0.14)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.001 (p 0.35)
* secondary, worse mean (n.s.): log QoE vs dashjs_dynamic: -0.016 (p 0.073)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.023 (p 0.053)

### v3pool / rl_ab8: failed checks

* mean easy vs hlsjs: tie (+1.480, p 0.053)
* mean easy vs pensieve_v12: tie (+0.350, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.327, p 0.22)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.378, p 0.057
* per-session medium vs bola: won 92/184, median -0.004, p 1.2e-06
* mean medium vs pensieve_v12: tie (+0.188, p 0.082)
* per-session hard vs bola: won 43/94, median -0.115, p 0.064
* per-session hard vs pensieve_ctrl13: won 48/94, median +0.003, p 0.078
* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.036
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.172
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.016
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 9/19, median -0.033
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.051
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.071
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.180
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.076
* scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.005
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.061
* scenario norway_3g:tram per-session vs bola: won 25/107, median -0.082
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.029
* scenario norway_3g:bus: 0.260 vs best competitor 0.274
* scenario norway_3g:train: -1.263 vs best competitor -1.244
* scenario norway_3g:ferry: -2.032 vs best competitor -2.003
* scenario norway_3g:metro: -6.002 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.187 vs best competitor 11.464
* scenario belgium_4g:train: 6.366 vs best competitor 8.808
* scenario norway_3g:tram: -0.961 vs best competitor -0.926
* secondary, significantly worse: switches vs dashjs_throughput: +3.543 (p 1.2e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.962 (p 0.0088)
* secondary, significantly worse: switches vs hlsjs: +6.889 (p 3e-41)
* secondary, significantly worse: switches vs festive: +5.616 (p 3.4e-44)
* secondary, significantly worse: switches vs robustmpc: +2.907 (p 2.1e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.031 (p 4.4e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.090 (p 1.8e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.207 (p 2.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.277 (p 1.5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.093 (p 3.2e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.030 (p 2.8e-09)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.003 (p 3.4e-22)
* secondary, significantly worse: oscillations vs hlsjs: +3.176 (p 5.8e-39)
* secondary, significantly worse: oscillations vs festive: +3.052 (p 2.9e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.163 (p 6.1e-26)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.341 (p 1.1e-25)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.081 (p 1.2e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.677 (p 3.8e-27)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.122 (p 3.9e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.022 (p 0.037)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.088 (p 2.6e-10)
* secondary, significantly worse: log QoE vs bola: -0.089 (p 2e-06)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.032 (p 0.0085)
* secondary, significantly worse: log QoE vs robustmpc: -0.038 (p 0.0057)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.085 (p 0.22)
* secondary, worse mean (n.s.): switches vs bola: +0.048 (p 0.61)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.138 (p 0.93)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.001 (p 0.27)

### v3pool / rl_ev48: failed checks

* per-session pooled vs pensieve_ctrl13: won 158/289, median +0.012, p 0.055
* per-session easy vs dashjs_throughput: won 8/11, median +0.537, p 0.05
* mean easy vs hlsjs: tie (+1.213, p 0.058)
* per-session easy vs hlsjs: won 8/11, median +0.564, p 0.05
* mean easy vs pensieve_v12: tie (+0.083, p 0.61)
* per-session easy vs pensieve_v12: won 8/11, median +0.184, p 0.32
* mean easy vs pensieve_ctrl13: tie (+0.060, p 0.8)
* per-session easy vs pensieve_ctrl13: won 8/11, median +0.204, p 0.29
* mean medium vs pensieve_v12: tie (+0.197, p 0.091)
* per-session medium vs pensieve_ctrl13: won 102/184, median +0.014, p 0.33
* per-session hard vs bola: won 41/94, median -0.122, p 0.14
* per-session hard vs pensieve_ctrl13: won 48/94, median +0.004, p 0.1
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.277
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.354
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.008
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 2/11, median -0.049
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.082
* scenario norway_3g:train per-session vs pensieve_ctrl13: won 9/19, median -0.012
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.349
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.116
* scenario norway_3g:ferry per-session vs pensieve_v12: won 10/21, median -0.012
* scenario norway_3g:ferry per-session vs pensieve_ctrl13: won 10/21, median -0.065
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.174
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.078
* scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.007
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.089
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.106
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.053
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.001
* scenario belgium_4g:car: 14.032 vs best competitor 14.100
* scenario norway_3g:bus: 0.238 vs best competitor 0.274
* scenario norway_3g:train: -1.356 vs best competitor -1.244
* scenario norway_3g:ferry: -2.020 vs best competitor -2.003
* scenario norway_3g:metro: -5.980 vs best competitor -5.879
* scenario norway_3g:car: 0.177 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.257 vs best competitor 11.464
* scenario belgium_4g:foot: 12.424 vs best competitor 12.498
* scenario belgium_4g:train: 6.706 vs best competitor 8.808
* scenario norway_3g:tram: -0.936 vs best competitor -0.926
* secondary, significantly worse: switches vs dashjs_throughput: +4.529 (p 3.4e-39)
* secondary, significantly worse: switches vs bola: +1.035 (p 0.0085)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.948 (p 1.8e-06)
* secondary, significantly worse: switches vs hlsjs: +7.875 (p 1.2e-42)
* secondary, significantly worse: switches vs festive: +6.602 (p 1.3e-44)
* secondary, significantly worse: switches vs robustmpc: +3.893 (p 2.6e-30)
* secondary, significantly worse: switches vs pensieve_v12: +2.017 (p 1.5e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.139 (p 1.9e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.256 (p 1.1e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.326 (p 7.4e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.143 (p 1.3e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.080 (p 6.1e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.671 (p 4.4e-31)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.557 (p 0.036)
* secondary, significantly worse: oscillations vs hlsjs: +3.844 (p 1.3e-40)
* secondary, significantly worse: oscillations vs festive: +3.720 (p 4.6e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.830 (p 8.1e-32)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.388 (p 2e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.129 (p 1.8e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.724 (p 1e-29)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.169 (p 0.00011)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.185 (p 0.0021)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.042 (p 0.0063)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.125 (p 1.2e-14)
* secondary, significantly worse: log QoE vs bola: -0.127 (p 3e-10)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.069 (p 9.8e-06)
* secondary, significantly worse: log QoE vs robustmpc: -0.076 (p 1.1e-06)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.426 (p 0.068)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_ctrl13: +0.007 (p 0.61)
* secondary, worse mean (n.s.): oscillations vs bola: +0.370 (p 0.096)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.239 (p 0.075)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.021 (p 0.077)

### v3pool / rl_ad3: failed checks

* mean medium vs pensieve_v12: tie (+0.188, p 0.07)
* per-session hard vs bola: won 42/94, median -0.106, p 0.061
* scenario ireland_5g:static per-session vs dashjs_throughput: won 17/41, median -0.213
* scenario ireland_5g:static per-session vs hlsjs: won 15/41, median -0.250
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.029
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* scenario norway_3g:train: -1.371 vs best competitor -1.244
* scenario norway_3g:ferry: -2.022 vs best competitor -2.003
* scenario norway_3g:metro: -6.002 vs best competitor -5.879
* scenario norway_3g:car: 0.191 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* scenario belgium_4g:train: 7.417 vs best competitor 8.808
* scenario norway_3g:tram: -0.966 vs best competitor -0.926
* secondary, significantly worse: switches vs dashjs_throughput: +3.834 (p 2.5e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.253 (p 0.00073)
* secondary, significantly worse: switches vs hlsjs: +7.180 (p 1.7e-42)
* secondary, significantly worse: switches vs festive: +5.907 (p 7.3e-45)
* secondary, significantly worse: switches vs robustmpc: +3.197 (p 3.3e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.322 (p 9e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.115 (p 1.1e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.232 (p 1.7e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.302 (p 1.5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.119 (p 1.3e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.056 (p 3.4e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.052 (p 1.8e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.225 (p 1.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.100 (p 2.6e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.211 (p 1.3e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.303 (p 4.1e-20)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.043 (p 2.4e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.639 (p 4.1e-28)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.084 (p 6.2e-09)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.085 (p 9e-10)
* secondary, significantly worse: log QoE vs bola: -0.086 (p 4.8e-06)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.029 (p 0.0088)
* secondary, significantly worse: log QoE vs robustmpc: -0.035 (p 0.0063)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.107 (p 0.39)
* secondary, worse mean (n.s.): switches vs bola: +0.339 (p 0.23)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.100 (p 0.61)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.016 (p 0.07)

### v3pool / rl_ab6_ev48: failed checks

* per-session pooled vs pensieve_ctrl13: won 157/289, median +0.008, p 0.085
* per-session easy vs dashjs_throughput: won 8/11, median +0.537, p 0.05
* mean easy vs hlsjs: tie (+1.213, p 0.058)
* per-session easy vs hlsjs: won 8/11, median +0.564, p 0.05
* mean easy vs pensieve_v12: tie (+0.083, p 0.61)
* per-session easy vs pensieve_v12: won 8/11, median +0.184, p 0.32
* mean easy vs pensieve_ctrl13: tie (+0.060, p 0.8)
* per-session easy vs pensieve_ctrl13: won 8/11, median +0.204, p 0.29
* mean medium vs pensieve_v12: tie (+0.179, p 0.12)
* per-session medium vs pensieve_ctrl13: won 102/184, median +0.008, p 0.38
* per-session hard vs bola: won 43/94, median -0.126, p 0.2
* per-session hard vs pensieve_ctrl13: won 47/94, median -0.004, p 0.12
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.322
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.354
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.008
* scenario norway_3g:bus per-session vs pensieve_ctrl13: won 2/11, median -0.049
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* scenario norway_3g:train per-session vs festive: won 9/19, median -0.037
* scenario norway_3g:train per-session vs pensieve_ctrl13: won 9/19, median -0.012
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 18/37, median -0.009
* scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.410
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.116
* scenario norway_3g:ferry per-session vs pensieve_v12: won 10/21, median -0.012
* scenario norway_3g:ferry per-session vs pensieve_ctrl13: won 10/21, median -0.065
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.174
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.082
* scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.007
* scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.089
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.102
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.053
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.001
* scenario belgium_4g:car: 14.032 vs best competitor 14.100
* scenario norway_3g:bus: 0.238 vs best competitor 0.274
* scenario norway_3g:train: -1.251 vs best competitor -1.244
* scenario norway_3g:ferry: -2.020 vs best competitor -2.003
* scenario norway_3g:metro: -5.980 vs best competitor -5.879
* scenario norway_3g:car: 0.177 vs best competitor 0.588
* scenario belgium_4g:bicycle: 10.907 vs best competitor 11.464
* scenario belgium_4g:foot: 12.391 vs best competitor 12.498
* scenario belgium_4g:train: 6.547 vs best competitor 8.808
* scenario norway_3g:tram: -0.934 vs best competitor -0.926
* secondary, significantly worse: switches vs dashjs_throughput: +4.301 (p 9.2e-38)
* secondary, significantly worse: switches vs bola: +0.806 (p 0.029)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.720 (p 1.6e-05)
* secondary, significantly worse: switches vs hlsjs: +7.647 (p 1.4e-42)
* secondary, significantly worse: switches vs festive: +6.374 (p 1.7e-44)
* secondary, significantly worse: switches vs robustmpc: +3.664 (p 1.9e-29)
* secondary, significantly worse: switches vs pensieve_v12: +1.789 (p 6.9e-12)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.129 (p 2.6e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.246 (p 1.1e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.316 (p 8.4e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.133 (p 3.6e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.070 (p 3.4e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.526 (p 7.5e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.699 (p 2e-40)
* secondary, significantly worse: oscillations vs festive: +3.574 (p 7.3e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.685 (p 6.7e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.423 (p 8e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.163 (p 2.4e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.758 (p 2.8e-30)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.204 (p 0.0004)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.220 (p 0.001)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.042 (p 0.0059)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.126 (p 1.4e-14)
* secondary, significantly worse: log QoE vs bola: -0.127 (p 1.6e-10)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.070 (p 6.1e-06)
* secondary, significantly worse: log QoE vs robustmpc: -0.076 (p 9.6e-07)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.197 (p 0.33)
* secondary, worse mean (n.s.): oscillations vs bola: +0.225 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.412 (p 0.086)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.093 (p 0.33)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.022 (p 0.058)
