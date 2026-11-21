# v4 development run v4_d21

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
| ow_xA | 11.998 | 4.840 | 1.224 | 3.763 |
| E | 12.546 | 4.905 | 1.122 | 3.785 |
| ow05_ff12 | 12.121 | 4.823 | 1.213 | 3.755 |
| E_xA | 12.556 | **4.987** | 1.286 | **3.895** |
| E_xB | **12.568** | 4.967 | **1.287** | 3.884 |
| ow_xB | 11.937 | 4.804 | 1.261 | 3.754 |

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
| ow_xA | 14.393 | 14.253 | 11.689 | 12.168 | 0.479 | -1.388 | 5.752 | -1.995 | -5.982 | 0.672 | 11.200 | 12.977 | 7.152 | -0.900 | 14.771 | 9.341 | 6.995 | 9.071 | 4.268 | 2.674 | 1.951 | 1.253 | 3.231 | -4.446 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| ow05_ff12 | 14.468 | 14.214 | 11.704 | 12.054 | 0.499 | -1.409 | 5.988 | -1.946 | -5.858 | 0.672 | 11.752 | 12.978 | 7.359 | -0.911 | 14.761 | 9.585 | 7.056 | 9.015 | 4.255 | 2.829 | 2.027 | 1.329 | 3.271 | -5.090 |
| E_xA | 14.590 | 14.386 | 12.051 | 12.323 | 0.570 | -1.484 | 6.732 | -1.871 | -5.978 | 0.658 | 11.763 | 12.869 | 8.435 | -0.894 | 14.925 | 10.317 | 7.554 | 9.667 | 4.284 | 2.676 | 2.201 | 0.832 | 3.592 | -5.932 |
| E_xB | 14.611 | 14.386 | 12.062 | 12.285 | 0.328 | -1.463 | 6.829 | -1.905 | -5.944 | 0.632 | 11.983 | 12.819 | 8.097 | -0.902 | 14.894 | 10.348 | 7.521 | 9.578 | 4.298 | 2.860 | 2.185 | -0.080 | 3.625 | -5.765 |
| ow_xB | 14.257 | 14.229 | 11.560 | 12.006 | 0.421 | -1.382 | 5.600 | -1.959 | -5.945 | 0.656 | 10.997 | 12.891 | 6.818 | -0.866 | 14.833 | 9.241 | 6.797 | 9.051 | 4.240 | 2.593 | 1.944 | 1.238 | 3.412 | -4.488 |

ow_xA: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
ow05_ff12: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
E_xA: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_A)
E_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
ow_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)

## ow_xA minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.727 | [+1.548, +1.926] | 745/879 | 1.2e-60 | 6.8e-106 | BETTER |
| pooled | bola | +0.903 | [+0.780, +1.027] | 623/879 | 8.6e-42 | 7.3e-54 | BETTER |
| pooled | dashjs_dynamic | +2.207 | [+2.043, +2.382] | 804/879 | 6.9e-107 | 5e-127 | BETTER |
| pooled | bba0 | +9.259 | [+8.352, +10.202] | 697/879 | 1.1e-70 | 1.2e-90 | BETTER |
| pooled | hlsjs | +3.945 | [+3.431, +4.496] | 756/879 | 1.1e-42 | 6.9e-104 | BETTER |
| pooled | festive | +4.752 | [+4.387, +5.108] | 764/879 | 2.1e-110 | 4e-114 | BETTER |
| pooled | robustmpc | +0.880 | [+0.772, +0.991] | 721/879 | 8e-51 | 3.3e-83 | BETTER |
| pooled | pensieve_v12 | +1.715 | [+1.445, +2.015] | 704/879 | 9.4e-30 | 9.3e-62 | BETTER |
| pooled | pensieve_ctrl13 | +1.757 | [+1.473, +2.063] | 688/879 | 2.3e-29 | 3.7e-57 | BETTER |
| easy | dashjs_throughput | +1.074 | [+0.784, +1.370] | 32/37 | 2.3e-08 | 3.6e-08 | BETTER |
| easy | bola | +1.978 | [+1.541, +2.478] | 37/37 | 9.1e-10 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.459 | [+1.981, +2.965] | 37/37 | 1.3e-11 | 1.9e-11 | BETTER |
| easy | bba0 | +0.495 | [+0.093, +0.915] | 23/37 | 0.027 | 0.079 | BETTER |
| easy | hlsjs | +2.183 | [+1.404, +3.056] | 31/37 | 1.4e-05 | 3e-06 | BETTER |
| easy | festive | +11.760 | [+10.648, +12.826] | 37/37 | 3e-21 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.479 | [+1.144, +1.827] | 35/37 | 6.8e-10 | 6e-10 | BETTER |
| easy | pensieve_v12 | +1.532 | [+0.734, +2.471] | 32/37 | 0.0017 | 3.2e-05 | BETTER |
| easy | pensieve_ctrl13 | +1.386 | [+0.608, +2.265] | 30/37 | 0.0027 | 0.0005 | BETTER |
| medium | dashjs_throughput | +1.751 | [+1.523, +2.019] | 429/507 | 7.3e-37 | 5e-62 | BETTER |
| medium | bola | +1.033 | [+0.873, +1.195] | 373/507 | 3.1e-31 | 5.4e-38 | BETTER |
| medium | dashjs_dynamic | +2.350 | [+2.150, +2.558] | 471/507 | 5.2e-77 | 1.1e-75 | BETTER |
| medium | bba0 | +9.624 | [+8.419, +10.888] | 401/507 | 5.1e-43 | 9.4e-54 | BETTER |
| medium | hlsjs | +4.019 | [+3.400, +4.688] | 436/507 | 9.7e-30 | 1.3e-60 | BETTER |
| medium | festive | +5.410 | [+4.936, +5.895] | 452/507 | 5.5e-76 | 1e-70 | BETTER |
| medium | robustmpc | +0.910 | [+0.783, +1.036] | 425/507 | 1.3e-37 | 1e-49 | BETTER |
| medium | pensieve_v12 | +1.851 | [+1.462, +2.287] | 402/507 | 2.7e-17 | 3.3e-32 | BETTER |
| medium | pensieve_ctrl13 | +1.860 | [+1.469, +2.295] | 386/507 | 3.2e-17 | 4.6e-29 | BETTER |
| hard | dashjs_throughput | +1.762 | [+1.457, +2.109] | 284/335 | 6.6e-23 | 6.3e-41 | BETTER |
| hard | bola | +0.587 | [+0.397, +0.792] | 213/335 | 1.6e-08 | 1.3e-10 | BETTER |
| hard | dashjs_dynamic | +1.962 | [+1.665, +2.292] | 296/335 | 9.5e-29 | 3e-47 | BETTER |
| hard | bba0 | +9.674 | [+8.209, +11.198] | 273/335 | 1.9e-29 | 2.8e-38 | BETTER |
| hard | hlsjs | +4.028 | [+3.117, +5.106] | 289/335 | 2.7e-14 | 3.1e-41 | BETTER |
| hard | festive | +2.983 | [+2.502, +3.468] | 275/335 | 5.3e-28 | 7.4e-38 | BETTER |
| hard | robustmpc | +0.767 | [+0.582, +0.983] | 261/335 | 6.3e-13 | 1.2e-29 | BETTER |
| hard | pensieve_v12 | +1.529 | [+1.141, +1.950] | 270/335 | 6.5e-13 | 2.8e-28 | BETTER |
| hard | pensieve_ctrl13 | +1.642 | [+1.222, +2.103] | 272/335 | 1.8e-12 | 4.6e-28 | BETTER |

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
| ow_xA | 3.763 | 2.303 | -1.758 | -9.809 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| ow05_ff12 | 3.755 | 2.424 | -1.801 | -10.252 |
| E_xA | 3.895 | 2.690 | -1.785 | -11.819 |
| E_xB | 3.884 | 2.535 | -1.713 | -11.773 |
| ow_xB | 3.754 | 2.314 | -1.493 | -9.480 |

ow_xA CVaR10 minus each competitor's: dashjs_throughput +5.195, bola +1.150, dashjs_dynamic +4.498, bba0 +38.259, hlsjs +14.581, festive +2.435, robustmpc +0.571, pensieve_v12 +5.748, pensieve_ctrl13 +6.280

## Every benchmark metric, pooled (mean per session; last columns: ow_xA vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | ow_xA | E | ow05_ff12 | E_xA | E_xB | ow_xB | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.763 | 3.785 | 3.755 | 3.895 | 3.884 | 3.754 | +0.880 | 1.9e-83 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 4.989 | 5.497 | 5.055 | 5.493 | 5.445 | 4.945 | +0.700 | 8.1e-85 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | 0.203 | -1.189 | -0.024 | -0.749 | -0.652 | 0.293 | +1.402 | 1.7e-70 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.035 | 2.073 | 2.030 | 2.089 | 2.091 | 2.036 | +0.087 | 5.5e-30 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.358 | 8.862 | 8.427 | 8.868 | 8.867 | 8.353 | +0.595 | 1.3e-59 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.868 | 2.916 | 2.878 | 2.921 | 2.921 | 2.864 | +0.095 | 1e-44 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 5.986 | 6.741 | 6.088 | 6.673 | 6.596 | 5.921 | +0.819 | 1e-98 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.539 | 0.641 | 0.554 | 0.629 | 0.622 | 0.535 | +0.063 | 3.5e-88 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 53.3% | 58.6% | 54.1% | 58.0% | 57.9% | 53.2% | +0.030 | 1.4e-20 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.462 | 5.499 | 3.776 | 5.023 | 4.868 | 3.318 | -0.074 | 0.3 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.559 | 0.999 | 0.612 | 0.867 | 0.825 | 0.545 | -0.041 | 0.11 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 27.4% | 46.8% | 31.9% | 41.8% | 40.8% | 26.5% | -0.014 | 0.35 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.013 | 0.021 | 0.014 | 0.019 | 0.018 | 0.012 | -0.000 | 0.3 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 2.1e-107 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 9.870 | 10.453 | 10.146 | 10.113 | 9.889 | 9.704 | +2.696 | 3.8e-56 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.547 | 0.615 | 0.555 | 0.593 | 0.577 | 0.538 | +0.185 | 8e-72 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 5.986 | 6.741 | 6.088 | 6.673 | 6.596 | 5.921 | +0.819 | 1e-98 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.676 | 2.341 | 1.778 | 2.185 | 2.135 | 1.629 | -0.246 | 1.9e-45 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.547 | 0.615 | 0.555 | 0.593 | 0.577 | 0.538 | +0.185 | 8e-72 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.109 | 3.251 | 3.131 | 3.230 | 3.224 | 3.102 | +0.107 | 6e-40 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.371 | 4.197 | 4.344 | 4.244 | 4.257 | 4.380 | +0.021 | 4.1e-25 | better |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.171 | 0.305 | 0.187 | 0.265 | 0.252 | 0.167 | -0.013 | 0.14 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.142 | 4.324 | 3.417 | 4.107 | 3.995 | 3.074 | -0.589 | 1.5e-45 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.169 | 3.533 | 3.196 | 3.491 | 3.447 | 3.132 | +0.866 | 8.2e-14 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.6% | 13.0% | 14.0% | 12.7% | 13.1% | 13.9% | +0.018 | 2.7e-27 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.964 | 1.849 | 1.813 | 2.032 | 1.990 | 1.922 | +0.572 | 5.9e-58 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.623 | 3.785 | 3.726 | 3.643 | 3.444 | 3.400 | +2.462 | 2.1e-91 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 146.809 | 165.317 | 149.303 | 163.658 | 161.761 | 145.209 | +20.084 | 1e-98 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.563 | 10.756 | 11.427 | 10.903 | 10.961 | 11.590 | -0.206 | 4e-36 | worse |
| decision time ms | 0.018 | 0.022 | 0.024 | 0.017 | 0.019 | 0.022 | 1.945 | 0.468 | 0.468 | 21.556 | 21.967 | 21.535 | 21.955 | 21.976 | 21.529 | +19.610 | 5.6e-144 | worse |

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
| E_xA | 4.995 / 0.356 / 3.64 | 0.935 / 0.254 / 1.61 | 5.317 / 0.322 / 5.54 | 4.174 / 0.475 / 5.85 |
| E_xB | 4.974 / 0.356 / 3.59 | 0.916 / 0.270 / 1.57 | 5.330 / 0.333 / 5.53 | 4.163 / 0.456 / 5.63 |
| ow_xA | 4.636 / 0.288 / 3.26 | 0.858 / 0.230 / 1.40 | 5.070 / 0.244 / 5.04 | 4.076 / 0.286 / 3.69 |
| ow_xB | 4.593 / 0.274 / 3.23 | 0.859 / 0.254 / 1.33 | 4.957 / 0.256 / 5.23 | 4.085 / 0.268 / 3.46 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| ow05_ff12 | 3.755 | 12.121 | 4.823 | 1.213 | 22/24 | 2 | 26 | 4 |
| E_xA | 3.895 | 12.556 | 4.987 | 1.286 | 19/24 | 6 | 33 | 3 |
| E_xB | 3.884 | 12.568 | 4.967 | 1.287 | 19/24 | 5 | 32 | 2 |
| ow_xA | 3.763 | 11.998 | 4.840 | 1.224 | 19/24 | 8 | 24 | 1 |
| ow_xB | 3.754 | 11.937 | 4.804 | 1.261 | 19/24 | 9 | 22 | 2 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ow05_ff12 | E_xA | E_xB | ow_xA | ow_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 3.776 | 5.023 | 4.868 | 3.462 | 3.318 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.612 | 0.867 | 0.825 | 0.559 | 0.545 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.319 | 0.418 | 0.408 | 0.274 | 0.265 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.417 | 4.107 | 3.995 | 3.142 | 3.074 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.146 | 10.113 | 9.889 | 9.870 | 9.704 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.555 | 0.593 | 0.577 | 0.547 | 0.538 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.726 | 3.643 | 3.444 | 3.623 | 3.400 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.088 | 6.673 | 6.596 | 5.986 | 5.921 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.878 | 2.921 | 2.921 | 2.868 | 2.864 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.024 | -0.749 | -0.652 | 0.203 | 0.293 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.030 | 2.089 | 2.091 | 2.035 | 2.036 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.200 | 3.302 | 3.307 | 3.216 | 3.216 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 2.089 | 2.117 | 2.153 | 2.121 | 2.139 |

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

### all / E_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.003
* scenario norway_3g:train: -1.484 vs best competitor -1.244
* scenario norway_3g:metro: -5.978 vs best competitor -5.879
* scenario belgium_4g:train: 8.435 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.676 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.932 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.320 (p 1.2e-17)
* secondary, significantly worse: rebuffer s vs festive: +1.216 (p 2.6e-12)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.487 (p 5.4e-21)
* secondary, significantly worse: stall events vs bola: +0.201 (p 1.8e-12)
* secondary, significantly worse: stall events vs festive: +0.127 (p 2.7e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.267 (p 6.9e-19)
* secondary, significantly worse: sessions with a stall vs bola: +0.138 (p 3e-18)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.098 (p 2.3e-10)
* secondary, significantly worse: sessions with a stall vs festive: +0.192 (p 2.3e-27)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.130 (p 5e-15)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.076 (p 3.4e-06)
* secondary, significantly worse: longest stall s vs bola: +1.002 (p 7e-19)
* secondary, significantly worse: longest stall s vs festive: +1.171 (p 3.2e-17)
* secondary, significantly worse: longest stall s vs robustmpc: +0.377 (p 8.4e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +3.247 (p 1.2e-80)
* secondary, significantly worse: switches vs hlsjs: +7.862 (p 2.5e-130)
* secondary, significantly worse: switches vs festive: +6.687 (p 2.2e-136)
* secondary, significantly worse: switches vs robustmpc: +2.939 (p 5.1e-57)
* secondary, significantly worse: switches vs pensieve_v12: +1.581 (p 1.7e-22)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.323 (p 1.4e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.219 (p 6.9e-96)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.455 (p 3.7e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.543 (p 8.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.231 (p 8.2e-89)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.212 (p 4e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.198 (p 2e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.082 (p 9.5e-70)
* secondary, significantly worse: oscillations vs hlsjs: +3.531 (p 2.1e-120)
* secondary, significantly worse: oscillations vs festive: +3.443 (p 9.1e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.481 (p 8.1e-93)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.367 (p 7e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.116 (p 0.0032)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.088 (p 4e-05)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.006 (p 0.72)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.033 (p 0.051)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.027 (p 0.084)

### all / E_xB: failed checks

* scenario norway_3g:train: -1.463 vs best competitor -1.244
* scenario norway_3g:metro: -5.944 vs best competitor -5.879
* scenario belgium_4g:train: 8.097 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.080 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.765 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.165 (p 2.7e-16)
* secondary, significantly worse: rebuffer s vs festive: +1.061 (p 1.5e-10)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.332 (p 6.6e-19)
* secondary, significantly worse: stall events vs bola: +0.159 (p 1.9e-09)
* secondary, significantly worse: stall events vs festive: +0.085 (p 0.00012)
* secondary, significantly worse: stall events vs robustmpc: +0.225 (p 7e-16)
* secondary, significantly worse: sessions with a stall vs bola: +0.129 (p 2.9e-16)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.089 (p 9e-09)
* secondary, significantly worse: sessions with a stall vs festive: +0.183 (p 3.4e-25)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.121 (p 1.6e-13)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.067 (p 5.6e-05)
* secondary, significantly worse: longest stall s vs bola: +0.890 (p 5e-19)
* secondary, significantly worse: longest stall s vs festive: +1.059 (p 8.5e-16)
* secondary, significantly worse: longest stall s vs robustmpc: +0.265 (p 3.4e-11)
* secondary, significantly worse: switches vs dashjs_throughput: +3.023 (p 1.3e-75)
* secondary, significantly worse: switches vs hlsjs: +7.638 (p 1.3e-129)
* secondary, significantly worse: switches vs festive: +6.463 (p 1.1e-135)
* secondary, significantly worse: switches vs robustmpc: +2.714 (p 9.5e-53)
* secondary, significantly worse: switches vs pensieve_v12: +1.357 (p 4.7e-17)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.099 (p 1.9e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.204 (p 4.8e-90)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.439 (p 2.7e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.527 (p 1.2e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.215 (p 1.8e-85)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.197 (p 1e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.182 (p 7e-57)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.883 (p 2.9e-63)
* secondary, significantly worse: oscillations vs hlsjs: +3.332 (p 1.2e-118)
* secondary, significantly worse: oscillations vs festive: +3.243 (p 1.3e-117)
* secondary, significantly worse: oscillations vs robustmpc: +2.282 (p 5.3e-86)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.168 (p 0.0088)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.165 (p 1.3e-08)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.024 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.018 (p 0.27)

### all / ow_xA: failed checks

* per-session easy vs bba0: won 23/37, median +0.265, p 0.079
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.396
* scenario norway_3g:train: -1.388 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.200 vs best competitor 11.464
* scenario belgium_4g:train: 7.152 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.674 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.049 (p 0.0012)
* secondary, significantly worse: longest stall s vs festive: +0.205 (p 0.046)
* secondary, significantly worse: switches vs dashjs_throughput: +3.005 (p 4.7e-75)
* secondary, significantly worse: switches vs hlsjs: +7.620 (p 6.2e-132)
* secondary, significantly worse: switches vs festive: +6.445 (p 1.4e-133)
* secondary, significantly worse: switches vs robustmpc: +2.696 (p 4.5e-56)
* secondary, significantly worse: switches vs pensieve_v12: +1.339 (p 7.8e-17)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.081 (p 1.4e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.174 (p 2.1e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.409 (p 7.4e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.498 (p 3.2e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.185 (p 8.1e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.167 (p 6.7e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.153 (p 4.1e-41)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.063 (p 2.6e-70)
* secondary, significantly worse: oscillations vs hlsjs: +3.512 (p 4.9e-120)
* secondary, significantly worse: oscillations vs festive: +3.423 (p 2.5e-119)
* secondary, significantly worse: oscillations vs robustmpc: +2.462 (p 1.5e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.348 (p 0.00016)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.097 (p 0.0084)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.315 (p 2.6e-39)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.775 (p 3.8e-48)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.042 (p 2.2e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.028 (p 4.3e-05)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.037 (p 0.23)

### all / ow_xB: failed checks

* per-session easy vs bba0: won 23/37, median +0.265, p 0.097
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.004
* scenario norway_3g:tram per-session vs bola: won 53/107, median +0.000
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.452
* scenario norway_3g:train: -1.382 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.997 vs best competitor 11.464
* scenario belgium_4g:train: 6.818 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.593 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.040 (p 0.01)
* secondary, significantly worse: switches vs dashjs_throughput: +2.838 (p 3e-71)
* secondary, significantly worse: switches vs hlsjs: +7.454 (p 2.1e-131)
* secondary, significantly worse: switches vs festive: +6.279 (p 7.4e-133)
* secondary, significantly worse: switches vs robustmpc: +2.530 (p 7.2e-52)
* secondary, significantly worse: switches vs pensieve_v12: +1.173 (p 3.1e-13)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.915 (p 3.8e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.165 (p 6.8e-69)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.400 (p 3.5e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.489 (p 7.4e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.176 (p 1.7e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.158 (p 4.8e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.144 (p 6e-37)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.840 (p 2.4e-63)
* secondary, significantly worse: oscillations vs hlsjs: +3.289 (p 2.8e-118)
* secondary, significantly worse: oscillations vs festive: +3.200 (p 1.6e-117)
* secondary, significantly worse: oscillations vs robustmpc: +2.239 (p 6.6e-85)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.125 (p 0.034)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.380 (p 1e-50)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.840 (p 3.1e-54)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.047 (p 1.1e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.033 (p 2.3e-06)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.138 (p 0.14)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.013 (p 0.11)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| ow05_ff12 | 4.047 | 11.177 | 5.464 | 1.379 | 10/10 | 1 | 31 | 2 |
| E_xA | 4.174 | 11.735 | 5.655 | 1.373 | 8/10 | 2 | 35 | 3 |
| E_xB | 4.163 | 11.747 | 5.644 | 1.359 | 8/10 | 2 | 35 | 2 |
| ow_xA | 4.076 | 11.012 | 5.485 | 1.440 | 9/10 | 4 | 24 | 3 |
| ow_xB | 4.085 | 10.961 | 5.452 | 1.511 | 9/10 | 4 | 24 | 1 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ow05_ff12 | E_xA | E_xB | ow_xA | ow_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.113 | 5.845 | 5.630 | 3.686 | 3.462 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.627 | 0.947 | 0.888 | 0.561 | 0.532 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.349 | 0.475 | 0.456 | 0.286 | 0.268 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.393 | 4.397 | 4.224 | 3.030 | 2.923 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 10.698 | 10.620 | 10.502 | 10.347 | 10.241 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.659 | 0.714 | 0.695 | 0.647 | 0.635 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.771 | 3.702 | 3.532 | 3.700 | 3.473 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.545 | 7.292 | 7.192 | 6.423 | 6.346 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 2.996 | 3.054 | 3.056 | 2.989 | 2.987 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | 0.139 | -0.936 | -0.798 | 0.465 | 0.628 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.245 | 2.305 | 2.307 | 2.252 | 2.256 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.389 | 3.460 | 3.468 | 3.429 | 3.450 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 2.072 | 2.033 | 2.079 | 2.135 | 2.180 |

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

### irish4g / E_xA: failed checks

* scenario ireland_4g:bus_A: 2.676 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.932 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.953 (p 1.8e-22)
* secondary, significantly worse: rebuffer s vs festive: +1.856 (p 1.8e-18)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.033 (p 9.6e-25)
* secondary, significantly worse: stall events vs bola: +0.324 (p 2.4e-19)
* secondary, significantly worse: stall events vs festive: +0.275 (p 3.3e-12)
* secondary, significantly worse: stall events vs robustmpc: +0.381 (p 1.1e-23)
* secondary, significantly worse: sessions with a stall vs bola: +0.205 (p 3.2e-23)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.149 (p 6.2e-14)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 4.2e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.280 (p 3.2e-33)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.192 (p 9.9e-20)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.083 (p 9.4e-05)
* secondary, significantly worse: longest stall s vs bola: +1.468 (p 1.5e-20)
* secondary, significantly worse: longest stall s vs festive: +1.623 (p 1.2e-20)
* secondary, significantly worse: longest stall s vs robustmpc: +0.717 (p 0.0073)
* secondary, significantly worse: switches vs dashjs_throughput: +3.105 (p 7.5e-53)
* secondary, significantly worse: switches vs hlsjs: +8.342 (p 1.5e-90)
* secondary, significantly worse: switches vs festive: +7.215 (p 5e-94)
* secondary, significantly worse: switches vs robustmpc: +2.958 (p 2.4e-38)
* secondary, significantly worse: switches vs pensieve_v12: +1.854 (p 7.7e-21)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.249 (p 2.3e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.268 (p 6e-69)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.561 (p 8.2e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.659 (p 3.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.283 (p 5.5e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.287 (p 3.1e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.301 (p 7.4e-71)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.998 (p 3.4e-45)
* secondary, significantly worse: oscillations vs hlsjs: +3.583 (p 3.9e-83)
* secondary, significantly worse: oscillations vs festive: +3.512 (p 5e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.515 (p 2.1e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.636 (p 6e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.720 (p 9.5e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.056 (p 0.035)
* secondary, significantly worse: QoE mu 50 vs bola: -0.313 (p 9.9e-11)
* secondary, worse mean (n.s.): rebuffer s vs dashjs_dynamic: +0.041 (p 0.058)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.024 (p 0.17)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.025 (p 0.22)

### irish4g / E_xB: failed checks

* scenario ireland_4g:train_B: -0.080 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.765 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.737 (p 1.5e-20)
* secondary, significantly worse: rebuffer s vs festive: +1.640 (p 8.8e-16)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.817 (p 4.2e-22)
* secondary, significantly worse: stall events vs bola: +0.264 (p 1.7e-15)
* secondary, significantly worse: stall events vs festive: +0.215 (p 8.7e-10)
* secondary, significantly worse: stall events vs robustmpc: +0.322 (p 1.2e-19)
* secondary, significantly worse: sessions with a stall vs bola: +0.186 (p 1.3e-19)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.131 (p 5.9e-11)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.064 (p 0.0016)
* secondary, significantly worse: sessions with a stall vs festive: +0.261 (p 2.7e-29)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.173 (p 7.4e-17)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.064 (p 0.0031)
* secondary, significantly worse: longest stall s vs bola: +1.295 (p 6.5e-21)
* secondary, significantly worse: longest stall s vs festive: +1.450 (p 9.4e-19)
* secondary, significantly worse: longest stall s vs robustmpc: +0.544 (p 0.00037)
* secondary, significantly worse: switches vs dashjs_throughput: +2.986 (p 5.1e-52)
* secondary, significantly worse: switches vs hlsjs: +8.224 (p 3.7e-90)
* secondary, significantly worse: switches vs festive: +7.097 (p 4.6e-94)
* secondary, significantly worse: switches vs robustmpc: +2.839 (p 8.1e-38)
* secondary, significantly worse: switches vs pensieve_v12: +1.736 (p 3.1e-18)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.131 (p 5.6e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.249 (p 3.5e-65)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.542 (p 1.2e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.640 (p 3.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.264 (p 1.5e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.268 (p 8.2e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.282 (p 1.3e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.829 (p 9e-42)
* secondary, significantly worse: oscillations vs hlsjs: +3.414 (p 8.8e-83)
* secondary, significantly worse: oscillations vs festive: +3.342 (p 1.6e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.346 (p 6.5e-61)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.466 (p 4.8e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.551 (p 1.5e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.157 (p 0.00016)
* secondary, significantly worse: QoE mu 50 vs bola: -0.175 (p 3e-13)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.005 (p 0.79)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.007 (p 0.78)

### irish4g / ow_xA: failed checks

* mean easy vs bba0: tie (+0.383, p 0.18)
* per-session easy vs bba0: won 14/26, median +0.120, p 0.44
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.396
* scenario ireland_4g:bus_A: 2.674 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.092 (p 1.9e-06)
* secondary, significantly worse: longest stall s vs festive: +0.256 (p 0.0076)
* secondary, significantly worse: switches vs dashjs_throughput: +2.832 (p 6.7e-48)
* secondary, significantly worse: switches vs hlsjs: +8.069 (p 5.7e-92)
* secondary, significantly worse: switches vs festive: +6.942 (p 1.2e-92)
* secondary, significantly worse: switches vs robustmpc: +2.685 (p 1.3e-37)
* secondary, significantly worse: switches vs pensieve_v12: +1.581 (p 1.6e-15)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.976 (p 2e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.201 (p 8e-49)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.495 (p 2.7e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.592 (p 1e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.216 (p 6.8e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.220 (p 8.7e-50)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.234 (p 2.1e-51)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.997 (p 1.1e-45)
* secondary, significantly worse: oscillations vs hlsjs: +3.581 (p 3.9e-83)
* secondary, significantly worse: oscillations vs festive: +3.510 (p 1e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.514 (p 3e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.634 (p 1.9e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.719 (p 3.4e-10)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.405 (p 6.7e-37)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.926 (p 3.4e-35)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.062 (p 5.8e-11)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.051 (p 2.1e-09)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.31)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.003 (p 0.88)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.101 (p 0.082)

### irish4g / ow_xB: failed checks

* mean easy vs bba0: tie (+0.333, p 0.24)
* per-session easy vs bba0: won 14/26, median +0.171, p 0.48
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.452
* scenario ireland_4g:bus_A: 2.593 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.073 (p 0.00021)
* secondary, significantly worse: switches vs dashjs_throughput: +2.725 (p 3.2e-46)
* secondary, significantly worse: switches vs hlsjs: +7.963 (p 1.7e-91)
* secondary, significantly worse: switches vs festive: +6.836 (p 2.6e-92)
* secondary, significantly worse: switches vs robustmpc: +2.578 (p 9.9e-36)
* secondary, significantly worse: switches vs pensieve_v12: +1.475 (p 7.2e-14)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.869 (p 5.8e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.189 (p 1.7e-45)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.482 (p 3.7e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.580 (p 1.3e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.204 (p 1.3e-51)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.208 (p 1.5e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.222 (p 1.7e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.769 (p 2.2e-40)
* secondary, significantly worse: oscillations vs hlsjs: +3.354 (p 2.3e-82)
* secondary, significantly worse: oscillations vs festive: +3.283 (p 3.3e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.286 (p 2.4e-59)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.407 (p 4.5e-05)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.492 (p 3.5e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.481 (p 2.1e-46)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.062 (p 0.012)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.003 (p 2.5e-39)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.064 (p 8.4e-12)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.053 (p 2.2e-10)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.149 (p 0.052)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| ow05_ff12 | 3.157 | 14.353 | 3.698 | 0.787 | 12/14 | 3 | 16 | 7 |
| E_xA | 3.325 | 14.497 | 3.813 | 1.063 | 11/14 | 4 | 17 | 10 |
| E_xB | 3.316 | 14.508 | 3.778 | 1.102 | 11/14 | 3 | 16 | 10 |
| ow_xA | 3.124 | 14.329 | 3.709 | 0.668 | 10/14 | 5 | 17 | 5 |
| ow_xB | 3.079 | 14.244 | 3.666 | 0.623 | 10/14 | 9 | 15 | 6 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ow05_ff12 | E_xA | E_xB | ow_xA | ow_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.089 | 3.345 | 3.313 | 3.005 | 3.024 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.581 | 0.702 | 0.696 | 0.554 | 0.571 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.256 | 0.301 | 0.311 | 0.249 | 0.260 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.465 | 3.515 | 3.527 | 3.370 | 3.383 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.017 | 9.076 | 8.637 | 8.896 | 8.609 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.344 | 0.346 | 0.337 | 0.344 | 0.342 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.633 | 3.522 | 3.263 | 3.467 | 3.253 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.154 | 5.409 | 5.380 | 5.095 | 5.053 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.637 | 2.649 | 2.647 | 2.622 | 2.611 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.359 | -0.368 | -0.355 | -0.333 | -0.392 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.592 | 1.649 | 1.650 | 1.593 | 1.588 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.813 | 2.979 | 2.979 | 2.780 | 2.737 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.126 | 2.287 | 2.306 | 2.092 | 2.054 |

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

### v3pool / E_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.003
* scenario norway_3g:train: -1.484 vs best competitor -1.244
* scenario norway_3g:metro: -5.978 vs best competitor -5.879
* scenario belgium_4g:train: 8.435 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.062 (p 0.015)
* secondary, significantly worse: switches vs dashjs_throughput: +3.536 (p 4.1e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.955 (p 0.0057)
* secondary, significantly worse: switches vs hlsjs: +6.882 (p 2.7e-40)
* secondary, significantly worse: switches vs festive: +5.609 (p 1.2e-42)
* secondary, significantly worse: switches vs robustmpc: +2.900 (p 4.8e-20)
* secondary, significantly worse: switches vs pensieve_v12: +1.024 (p 0.00042)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.120 (p 2.9e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.237 (p 5.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.307 (p 9.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.124 (p 1.7e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.061 (p 1.7e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.253 (p 6e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.426 (p 2.1e-38)
* secondary, significantly worse: oscillations vs festive: +3.301 (p 6.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.412 (p 9.6e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.152 (p 2.7e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.027 (p 0.65)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.372 (p 0.44)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.035 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.014 (p 0.64)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.003 (p 0.94)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.031 (p 0.21)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.051 (p 0.4)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.247 (p 0.53)
* secondary, worse mean (n.s.): switches vs bola: +0.042 (p 0.49)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.138 (p 0.21)

### v3pool / E_xB: failed checks

* scenario norway_3g:train: -1.463 vs best competitor -1.244
* scenario norway_3g:metro: -5.944 vs best competitor -5.879
* scenario belgium_4g:train: 8.097 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.073 (p 0.0039)
* secondary, significantly worse: switches vs dashjs_throughput: +3.097 (p 6e-25)
* secondary, significantly worse: switches vs hlsjs: +6.443 (p 1.7e-39)
* secondary, significantly worse: switches vs festive: +5.170 (p 8.8e-42)
* secondary, significantly worse: switches vs robustmpc: +2.460 (p 2.4e-16)
* secondary, significantly worse: switches vs pensieve_v12: +0.585 (p 0.049)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.111 (p 4e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.228 (p 5.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.298 (p 1.4e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.114 (p 4.9e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.051 (p 4.4e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.993 (p 6.7e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.166 (p 5.2e-37)
* secondary, significantly worse: oscillations vs festive: +3.042 (p 2.6e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.152 (p 1.1e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.182 (p 1.8e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.341 (p 0.4)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.028 (p 0.46)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.010 (p 0.7)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.93)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.024 (p 0.4)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.64)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.042 (p 0.082)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.063 (p 0.33)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.259 (p 0.48)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.516 (p 0.064)

### v3pool / ow_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario norway_3g:train: -1.388 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.200 vs best competitor 11.464
* scenario belgium_4g:train: 7.152 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.356 (p 1.7e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.775 (p 0.011)
* secondary, significantly worse: switches vs hlsjs: +6.702 (p 4e-40)
* secondary, significantly worse: switches vs festive: +5.429 (p 3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.720 (p 9.3e-20)
* secondary, significantly worse: switches vs pensieve_v12: +0.844 (p 0.0033)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.118 (p 7.5e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.235 (p 3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 5.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.122 (p 3.8e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.059 (p 2.4e-11)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.197 (p 6.3e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.370 (p 4.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.246 (p 9.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.356 (p 1.2e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.131 (p 3.9e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.467 (p 1.6e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.032 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.010 (p 0.69)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.102 (p 0.65)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.083 (p 0.26)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.58)

### v3pool / ow_xB: failed checks

* mean easy vs hlsjs: tie (+1.369, p 0.053)
* mean easy vs pensieve_ctrl13: tie (+0.216, p 0.27)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.004
* scenario norway_3g:tram per-session vs bola: won 53/107, median +0.000
* scenario norway_3g:train: -1.382 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.997 vs best competitor 11.464
* scenario belgium_4g:train: 6.818 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.069 (p 2.4e-26)
* secondary, significantly worse: switches vs hlsjs: +6.415 (p 8e-40)
* secondary, significantly worse: switches vs festive: +5.142 (p 1.1e-40)
* secondary, significantly worse: switches vs robustmpc: +2.433 (p 1.9e-17)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.116 (p 5.1e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.233 (p 2.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.303 (p 6.2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.119 (p 3.3e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.056 (p 2.4e-11)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.983 (p 2.2e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.156 (p 3.9e-37)
* secondary, significantly worse: oscillations vs festive: +3.031 (p 1.4e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.142 (p 7.2e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.173 (p 4.3e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.509 (p 1.5e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.051 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.021 (p 0.4)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.115 (p 0.78)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.488 (p 0.06)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.557 (p 0.07)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.78)
