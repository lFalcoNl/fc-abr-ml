# v4 development run v4_d22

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
| ow_xB | 11.937 | 4.804 | 1.261 | 3.754 |
| cz2_xA | 12.129 | 4.907 | 1.266 | 3.823 |
| cz2_xB | 12.076 | 4.872 | 1.338 | 3.828 |
| cz3_xA | 12.209 | 4.920 | 1.252 | 3.829 |
| cz3_xB | 12.130 | 4.886 | 1.327 | 3.835 |
| tr05_xA | 12.080 | 4.862 | 1.207 | 3.773 |
| tr05_xB | 11.991 | 4.879 | 1.260 | 3.799 |
| noow_xA | 11.998 | 4.881 | 1.301 | 3.816 |
| noow_xB | 11.945 | 4.812 | 1.259 | 3.758 |
| oonly_xA | 12.544 | 5.014 | 1.328 | 3.926 |
| oonly_xB | **12.553** | **5.037** | **1.403** | **3.968** |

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
| ow_xB | 14.257 | 14.229 | 11.560 | 12.006 | 0.421 | -1.382 | 5.600 | -1.959 | -5.945 | 0.656 | 10.997 | 12.891 | 6.818 | -0.866 | 14.833 | 9.241 | 6.797 | 9.051 | 4.240 | 2.593 | 1.944 | 1.238 | 3.412 | -4.488 |
| cz2_xA | 14.461 | 14.253 | 11.689 | 12.214 | 0.500 | -1.381 | 5.984 | -1.986 | -5.982 | 0.658 | 11.179 | 13.050 | 7.410 | -0.900 | 14.909 | 9.526 | 7.082 | 9.147 | 4.365 | 2.690 | 2.016 | 1.302 | 3.309 | -4.639 |
| cz2_xB | 14.495 | 14.229 | 11.580 | 12.031 | 0.429 | -1.379 | 5.829 | -1.942 | -5.945 | 0.656 | 11.027 | 12.963 | 7.104 | -0.865 | 14.833 | 9.447 | 6.978 | 9.143 | 4.331 | 2.632 | 2.040 | 1.253 | 3.472 | -4.387 |
| cz3_xA | 14.515 | 14.253 | 11.709 | 12.246 | 0.500 | -1.381 | 6.227 | -1.978 | -5.982 | 0.658 | 11.179 | 12.915 | 7.472 | -0.900 | 14.909 | 9.672 | 7.174 | 9.193 | 4.370 | 2.654 | 2.070 | 1.290 | 3.354 | -5.134 |
| cz3_xB | 14.461 | 14.229 | 11.662 | 12.077 | 0.433 | -1.377 | 6.093 | -1.935 | -5.945 | 0.656 | 11.027 | 12.822 | 7.111 | -0.865 | 14.833 | 9.570 | 7.035 | 9.205 | 4.335 | 2.669 | 2.084 | 1.293 | 3.515 | -4.912 |
| tr05_xA | 14.393 | 14.253 | 11.743 | 12.136 | 0.506 | -1.384 | 5.784 | -1.974 | -5.982 | 0.667 | 11.210 | 13.010 | 7.098 | -0.899 | 14.771 | 9.510 | 7.060 | 9.151 | 4.289 | 2.737 | 1.974 | 1.255 | 3.272 | -4.783 |
| tr05_xB | 14.257 | 14.229 | 11.573 | 12.047 | 0.442 | -1.384 | 5.663 | -1.984 | -5.945 | 0.651 | 10.986 | 12.926 | 6.873 | -0.865 | 14.741 | 9.392 | 6.881 | 9.104 | 4.370 | 2.585 | 1.978 | 1.235 | 3.453 | -4.688 |
| noow_xA | 14.393 | 14.253 | 11.689 | 12.177 | 0.479 | -1.392 | 5.847 | -1.985 | -5.985 | 0.672 | 11.717 | 12.977 | 7.152 | -0.903 | 14.771 | 9.341 | 6.995 | 9.131 | 4.327 | 2.672 | 1.959 | 1.271 | 3.378 | -4.330 |
| noow_xB | 14.257 | 14.229 | 11.560 | 12.016 | 0.421 | -1.386 | 5.692 | -1.953 | -5.949 | 0.656 | 11.635 | 12.891 | 6.818 | -0.860 | 14.833 | 9.257 | 6.797 | 9.098 | 4.227 | 2.591 | 1.952 | 0.394 | 3.452 | -4.344 |
| oonly_xA | 14.590 | 14.386 | 12.051 | 12.283 | 0.570 | -1.362 | 6.631 | -1.892 | -5.981 | 0.658 | 10.948 | 12.869 | 8.435 | -0.896 | 14.925 | 10.292 | 7.554 | 9.558 | 4.399 | 2.675 | 2.192 | 1.529 | 3.559 | -5.747 |
| oonly_xB | 14.611 | 14.386 | 12.062 | 12.227 | 0.329 | -1.365 | 6.730 | -1.929 | -5.944 | 0.632 | 11.270 | 12.819 | 8.097 | -0.862 | 14.894 | 10.318 | 7.521 | 9.479 | 4.485 | 2.857 | 2.175 | 1.536 | 3.712 | -5.695 |

ow_xA: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
ow_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
cz2_xA: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
cz2_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
cz3_xA: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
cz3_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
tr05_xA: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train)
tr05_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
noow_xA: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train, ireland_4g:bus_A)
noow_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B)
oonly_xA: above the best competitor in 18/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_A)
oonly_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_A)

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
| ow_xB | 3.754 | 2.314 | -1.493 | -9.480 |
| cz2_xA | 3.823 | 2.425 | -1.758 | -9.906 |
| cz2_xB | 3.828 | 2.416 | -1.478 | -9.472 |
| cz3_xA | 3.829 | 2.462 | -1.758 | -10.116 |
| cz3_xB | 3.835 | 2.423 | -1.651 | -9.706 |
| tr05_xA | 3.773 | 2.375 | -1.787 | -10.096 |
| tr05_xB | 3.799 | 2.405 | -1.493 | -9.587 |
| noow_xA | 3.816 | 2.339 | -1.630 | -9.625 |
| noow_xB | 3.758 | 2.349 | -1.493 | -9.806 |
| oonly_xA | 3.926 | 2.627 | -1.844 | -10.937 |
| oonly_xB | 3.968 | 2.463 | -1.796 | -10.344 |

ow_xA CVaR10 minus each competitor's: dashjs_throughput +5.195, bola +1.150, dashjs_dynamic +4.498, bba0 +38.259, hlsjs +14.581, festive +2.435, robustmpc +0.571, pensieve_v12 +5.748, pensieve_ctrl13 +6.280

## Every benchmark metric, pooled (mean per session; last columns: ow_xA vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | ow_xA | ow_xB | cz2_xA | cz2_xB | cz3_xA | cz3_xB | tr05_xA | tr05_xB | noow_xA | noow_xB | oonly_xA | oonly_xB | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.763 | 3.754 | 3.823 | 3.828 | 3.829 | 3.835 | 3.773 | 3.799 | 3.816 | 3.758 | 3.926 | 3.968 | +0.880 | 1.9e-83 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 4.989 | 4.945 | 5.065 | 5.026 | 5.112 | 5.077 | 5.034 | 4.997 | 5.051 | 4.998 | 5.416 | 5.380 | +0.700 | 8.1e-85 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | 0.203 | 0.293 | 0.215 | 0.347 | 0.098 | 0.226 | 0.108 | 0.318 | 0.228 | 0.154 | -0.405 | -0.133 | +1.402 | 1.7e-70 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.035 | 2.036 | 2.047 | 2.050 | 2.045 | 2.049 | 2.036 | 2.043 | 2.056 | 2.050 | 2.078 | 2.086 | +0.087 | 5.5e-30 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.358 | 8.353 | 8.445 | 8.445 | 8.489 | 8.488 | 8.414 | 8.426 | 8.483 | 8.458 | 8.747 | 8.763 | +0.595 | 1.3e-59 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.868 | 2.864 | 2.873 | 2.873 | 2.875 | 2.875 | 2.877 | 2.874 | 2.886 | 2.883 | 2.899 | 2.898 | +0.095 | 1e-44 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 5.986 | 5.921 | 6.049 | 5.982 | 6.097 | 6.036 | 6.104 | 6.026 | 6.078 | 6.016 | 6.525 | 6.444 | +0.819 | 1e-98 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.539 | 0.535 | 0.546 | 0.541 | 0.551 | 0.546 | 0.555 | 0.549 | 0.556 | 0.552 | 0.600 | 0.592 | +0.063 | 3.5e-88 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 53.3% | 53.2% | 53.6% | 53.5% | 53.9% | 53.8% | 54.2% | 54.1% | 54.5% | 54.4% | 56.4% | 56.2% | +0.030 | 1.4e-20 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.462 | 3.318 | 3.531 | 3.347 | 3.706 | 3.531 | 3.612 | 3.348 | 3.502 | 3.525 | 4.572 | 4.241 | -0.074 | 0.3 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.559 | 0.545 | 0.579 | 0.560 | 0.606 | 0.590 | 0.579 | 0.562 | 0.580 | 0.564 | 0.811 | 0.775 | -0.041 | 0.11 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 27.4% | 26.5% | 29.1% | 28.0% | 31.6% | 30.7% | 28.7% | 27.6% | 28.3% | 27.5% | 39.9% | 39.1% | -0.014 | 0.35 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.013 | 0.012 | 0.013 | 0.012 | 0.014 | 0.013 | 0.013 | 0.012 | 0.013 | 0.013 | 0.017 | 0.016 | -0.000 | 0.3 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 2.1e-107 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 9.870 | 9.704 | 9.539 | 9.358 | 9.305 | 9.098 | 10.544 | 10.332 | 10.349 | 10.163 | 9.555 | 9.367 | +2.696 | 3.8e-56 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.547 | 0.538 | 0.527 | 0.516 | 0.513 | 0.503 | 0.606 | 0.588 | 0.573 | 0.562 | 0.561 | 0.546 | +0.185 | 8e-72 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 5.986 | 5.921 | 6.049 | 5.982 | 6.097 | 6.036 | 6.104 | 6.026 | 6.078 | 6.016 | 6.525 | 6.444 | +0.819 | 1e-98 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.676 | 1.629 | 1.698 | 1.638 | 1.755 | 1.698 | 1.725 | 1.638 | 1.689 | 1.696 | 2.038 | 1.930 | -0.246 | 1.9e-45 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.547 | 0.538 | 0.527 | 0.516 | 0.513 | 0.503 | 0.606 | 0.588 | 0.573 | 0.562 | 0.561 | 0.546 | +0.185 | 8e-72 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.109 | 3.102 | 3.120 | 3.116 | 3.130 | 3.126 | 3.121 | 3.113 | 3.131 | 3.126 | 3.198 | 3.189 | +0.107 | 6e-40 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.371 | 4.380 | 4.361 | 4.371 | 4.346 | 4.354 | 4.361 | 4.372 | 4.364 | 4.371 | 4.264 | 4.278 | +0.021 | 4.1e-25 | better |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.171 | 0.167 | 0.177 | 0.171 | 0.185 | 0.181 | 0.177 | 0.172 | 0.177 | 0.173 | 0.248 | 0.237 | -0.013 | 0.14 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.142 | 3.074 | 3.190 | 3.097 | 3.318 | 3.236 | 3.269 | 3.089 | 3.170 | 3.194 | 3.934 | 3.695 | -0.589 | 1.5e-45 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.169 | 3.132 | 3.247 | 3.191 | 3.284 | 3.264 | 3.172 | 3.141 | 3.185 | 3.142 | 3.469 | 3.425 | +0.866 | 8.2e-14 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.6% | 13.9% | 13.7% | 14.0% | 13.8% | 14.1% | 13.7% | 14.0% | 13.4% | 13.7% | 13.0% | 13.3% | +0.018 | 2.7e-27 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.964 | 1.922 | 1.984 | 1.942 | 2.011 | 1.975 | 1.964 | 1.914 | 1.965 | 1.922 | 2.017 | 1.974 | +0.572 | 5.9e-58 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.623 | 3.400 | 3.350 | 3.127 | 3.156 | 2.959 | 4.171 | 3.899 | 3.868 | 3.615 | 3.358 | 3.210 | +2.462 | 2.1e-91 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 146.809 | 145.209 | 148.340 | 146.715 | 149.518 | 148.033 | 149.701 | 147.782 | 149.066 | 147.539 | 160.026 | 158.042 | +20.084 | 1e-98 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.563 | 11.590 | 11.506 | 11.535 | 11.455 | 11.479 | 11.473 | 11.504 | 11.496 | 11.524 | 11.033 | 11.089 | -0.206 | 4e-36 | worse |
| decision time ms | 0.017 | 0.021 | 0.023 | 0.017 | 0.018 | 0.022 | 1.889 | 0.462 | 0.458 | 21.121 | 21.153 | 21.163 | 21.138 | 21.143 | 21.139 | 21.116 | 21.143 | 21.081 | 21.082 | 21.487 | 21.467 | +19.232 | 5.6e-144 | worse |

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
| ow_xA | 4.636 / 0.288 / 3.26 | 0.858 / 0.230 / 1.40 | 5.070 / 0.244 / 5.04 | 4.076 / 0.286 / 3.69 |
| ow_xB | 4.593 / 0.274 / 3.23 | 0.859 / 0.254 / 1.33 | 4.957 / 0.256 / 5.23 | 4.085 / 0.268 / 3.46 |
| cz2_xA | 4.711 / 0.288 / 3.27 | 0.876 / 0.230 / 1.40 | 5.136 / 0.256 / 5.00 | 4.143 / 0.310 / 3.79 |
| cz2_xB | 4.678 / 0.274 / 3.23 | 0.880 / 0.254 / 1.33 | 5.017 / 0.256 / 5.23 | 4.171 / 0.290 / 3.51 |
| cz3_xA | 4.760 / 0.301 / 3.30 | 0.869 / 0.230 / 1.44 | 5.218 / 0.256 / 5.02 | 4.134 / 0.346 / 4.04 |
| cz3_xB | 4.726 / 0.288 / 3.26 | 0.870 / 0.254 / 1.36 | 5.113 / 0.267 / 5.23 | 4.163 / 0.327 / 3.77 |
| tr05_xA | 4.645 / 0.288 / 3.26 | 0.860 / 0.230 / 1.41 | 5.074 / 0.244 / 5.10 | 4.089 / 0.305 / 3.90 |
| tr05_xB | 4.604 / 0.288 / 3.20 | 0.865 / 0.254 / 1.33 | 4.990 / 0.256 / 5.14 | 4.145 / 0.283 / 3.52 |
| noow_xA | 4.662 / 0.288 / 3.28 | 0.873 / 0.246 / 1.43 | 5.093 / 0.256 / 5.05 | 4.145 / 0.295 / 3.74 |
| noow_xB | 4.627 / 0.274 / 3.26 | 0.885 / 0.262 / 1.33 | 4.972 / 0.267 / 5.23 | 4.079 / 0.280 / 3.77 |
| oonly_xA | 4.999 / 0.329 / 3.44 | 0.907 / 0.230 / 1.56 | 5.275 / 0.300 / 5.53 | 4.232 / 0.459 / 5.21 |
| oonly_xB | 4.976 / 0.342 / 3.40 | 0.927 / 0.254 / 1.42 | 5.277 / 0.311 / 5.51 | 4.294 / 0.439 / 4.75 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| ow_xA | 3.763 | 11.998 | 4.840 | 1.224 | 19/24 | 8 | 24 | 1 |
| ow_xB | 3.754 | 11.937 | 4.804 | 1.261 | 19/24 | 9 | 22 | 2 |
| cz2_xA | 3.823 | 12.129 | 4.907 | 1.266 | 19/24 | 6 | 23 | 3 |
| cz2_xB | 3.828 | 12.076 | 4.872 | 1.338 | 19/24 | 5 | 21 | 1 |
| cz3_xA | 3.829 | 12.209 | 4.920 | 1.252 | 19/24 | 6 | 24 | 4 |
| cz3_xB | 3.835 | 12.130 | 4.886 | 1.327 | 19/24 | 6 | 24 | 1 |
| tr05_xA | 3.773 | 12.080 | 4.862 | 1.207 | 20/24 | 6 | 25 | 3 |
| tr05_xB | 3.799 | 11.991 | 4.879 | 1.260 | 19/24 | 8 | 23 | 2 |
| noow_xA | 3.816 | 11.998 | 4.881 | 1.301 | 20/24 | 7 | 23 | 4 |
| noow_xB | 3.758 | 11.945 | 4.812 | 1.259 | 19/24 | 7 | 24 | 1 |
| oonly_xA | 3.926 | 12.544 | 5.014 | 1.328 | 18/24 | 7 | 31 | 4 |
| oonly_xB | 3.968 | 12.553 | 5.037 | 1.403 | 19/24 | 5 | 30 | 3 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | ow_xA | ow_xB | cz2_xA | cz2_xB | cz3_xA | cz3_xB | tr05_xA | tr05_xB | noow_xA | noow_xB | oonly_xA | oonly_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.462 | 3.318 | 3.531 | 3.347 | 3.706 | 3.531 | 3.612 | 3.348 | 3.502 | 3.525 | 4.572 | 4.241 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.559 | 0.545 | 0.579 | 0.560 | 0.606 | 0.590 | 0.579 | 0.562 | 0.580 | 0.564 | 0.811 | 0.775 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.274 | 0.265 | 0.291 | 0.280 | 0.316 | 0.307 | 0.287 | 0.276 | 0.283 | 0.275 | 0.399 | 0.391 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.142 | 3.074 | 3.190 | 3.097 | 3.318 | 3.236 | 3.269 | 3.089 | 3.170 | 3.194 | 3.934 | 3.695 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 9.870 | 9.704 | 9.539 | 9.358 | 9.305 | 9.098 | 10.544 | 10.332 | 10.349 | 10.163 | 9.555 | 9.367 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.547 | 0.538 | 0.527 | 0.516 | 0.513 | 0.503 | 0.606 | 0.588 | 0.573 | 0.562 | 0.561 | 0.546 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.623 | 3.400 | 3.350 | 3.127 | 3.156 | 2.959 | 4.171 | 3.899 | 3.868 | 3.615 | 3.358 | 3.210 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 5.986 | 5.921 | 6.049 | 5.982 | 6.097 | 6.036 | 6.104 | 6.026 | 6.078 | 6.016 | 6.525 | 6.444 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.868 | 2.864 | 2.873 | 2.873 | 2.875 | 2.875 | 2.877 | 2.874 | 2.886 | 2.883 | 2.899 | 2.898 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | 0.203 | 0.293 | 0.215 | 0.347 | 0.098 | 0.226 | 0.108 | 0.318 | 0.228 | 0.154 | -0.405 | -0.133 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.035 | 2.036 | 2.047 | 2.050 | 2.045 | 2.049 | 2.036 | 2.043 | 2.056 | 2.050 | 2.078 | 2.086 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.216 | 3.216 | 3.296 | 3.312 | 3.316 | 3.332 | 3.167 | 3.211 | 3.243 | 3.196 | 3.365 | 3.423 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 2.121 | 2.139 | 2.242 | 2.281 | 2.291 | 2.326 | 1.954 | 2.035 | 2.096 | 2.073 | 2.243 | 2.332 |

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

### all / cz2_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario norway_3g:train: -1.381 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* scenario belgium_4g:train: 7.410 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.690 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.066 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs bola: +0.085 (p 0.036)
* secondary, significantly worse: longest stall s vs festive: +0.254 (p 0.01)
* secondary, significantly worse: switches vs dashjs_throughput: +2.673 (p 2.8e-64)
* secondary, significantly worse: switches vs hlsjs: +7.289 (p 5.5e-131)
* secondary, significantly worse: switches vs festive: +6.114 (p 1.7e-132)
* secondary, significantly worse: switches vs robustmpc: +2.365 (p 6.5e-46)
* secondary, significantly worse: switches vs pensieve_v12: +1.008 (p 9.4e-11)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.750 (p 4.2e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.154 (p 2.6e-62)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.389 (p 5.4e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.478 (p 1.1e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.165 (p 8.2e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.147 (p 5.3e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.132 (p 2.9e-35)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.790 (p 1.4e-58)
* secondary, significantly worse: oscillations vs hlsjs: +3.239 (p 3.4e-117)
* secondary, significantly worse: oscillations vs festive: +3.150 (p 2.4e-116)
* secondary, significantly worse: oscillations vs robustmpc: +2.189 (p 9.5e-83)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.252 (p 9.6e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.713 (p 5.3e-43)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.037 (p 6.9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.023 (p 0.0059)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.011 (p 0.4)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.003 (p 0.85)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.075 (p 0.18)

### all / cz2_xB: failed checks

* scenario norway_3g:train: -1.379 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.027 vs best competitor 11.464
* scenario belgium_4g:train: 7.104 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.632 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.055 (p 0.00042)
* secondary, significantly worse: switches vs dashjs_throughput: +2.493 (p 4.8e-61)
* secondary, significantly worse: switches vs hlsjs: +7.108 (p 1.3e-130)
* secondary, significantly worse: switches vs festive: +5.933 (p 2e-131)
* secondary, significantly worse: switches vs robustmpc: +2.184 (p 1.5e-40)
* secondary, significantly worse: switches vs pensieve_v12: +0.827 (p 9.5e-08)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.569 (p 1.6e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.143 (p 3.3e-58)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.378 (p 2e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.466 (p 1.7e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.154 (p 1e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.136 (p 1.7e-47)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.121 (p 9.4e-32)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.567 (p 6.7e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.016 (p 2.5e-115)
* secondary, significantly worse: oscillations vs festive: +2.927 (p 2.4e-114)
* secondary, significantly worse: oscillations vs robustmpc: +1.966 (p 9.6e-74)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.319 (p 2.7e-36)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.779 (p 3.2e-48)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.038 (p 8.9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.024 (p 0.0023)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.160 (p 0.088)

### all / cz3_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario norway_3g:train: -1.381 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* scenario belgium_4g:train: 7.472 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.654 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.036 (p 0.0089)
* secondary, significantly worse: sessions with a stall vs festive: +0.091 (p 1e-08)
* secondary, significantly worse: longest stall s vs bola: +0.213 (p 0.0002)
* secondary, significantly worse: longest stall s vs festive: +0.382 (p 0.00017)
* secondary, significantly worse: switches vs dashjs_throughput: +2.439 (p 1.1e-55)
* secondary, significantly worse: switches vs hlsjs: +7.055 (p 5e-130)
* secondary, significantly worse: switches vs festive: +5.879 (p 4e-131)
* secondary, significantly worse: switches vs robustmpc: +2.131 (p 1.4e-38)
* secondary, significantly worse: switches vs pensieve_v12: +0.774 (p 2.9e-07)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.515 (p 4.6e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.139 (p 4e-54)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.375 (p 6e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.463 (p 1.7e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.150 (p 1.7e-56)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.132 (p 1.1e-48)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.118 (p 3e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.595 (p 3.4e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.044 (p 3.3e-114)
* secondary, significantly worse: oscillations vs festive: +2.956 (p 4.9e-113)
* secondary, significantly worse: oscillations vs robustmpc: +1.994 (p 5e-75)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.204 (p 4.5e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.665 (p 7.6e-38)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.036 (p 1e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.022 (p 0.041)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.003 (p 0.38)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.170 (p 0.13)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.028 (p 0.054)

### all / cz3_xB: failed checks

* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.048
* scenario norway_3g:train: -1.377 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.027 vs best competitor 11.464
* scenario belgium_4g:train: 7.111 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.669 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.027 (p 0.05)
* secondary, significantly worse: sessions with a stall vs festive: +0.082 (p 3.4e-07)
* secondary, significantly worse: longest stall s vs bola: +0.131 (p 0.0055)
* secondary, significantly worse: longest stall s vs festive: +0.300 (p 0.0039)
* secondary, significantly worse: switches vs dashjs_throughput: +2.232 (p 2.1e-51)
* secondary, significantly worse: switches vs hlsjs: +6.848 (p 1.1e-129)
* secondary, significantly worse: switches vs festive: +5.672 (p 1.4e-130)
* secondary, significantly worse: switches vs robustmpc: +1.924 (p 1.5e-32)
* secondary, significantly worse: switches vs pensieve_v12: +0.567 (p 0.00015)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.308 (p 0.0083)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.130 (p 1.1e-48)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.365 (p 4.4e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.453 (p 1.8e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.141 (p 5.1e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.123 (p 2.7e-43)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.108 (p 2.1e-27)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.398 (p 1.1e-42)
* secondary, significantly worse: oscillations vs hlsjs: +2.848 (p 6e-114)
* secondary, significantly worse: oscillations vs festive: +2.759 (p 4.4e-113)
* secondary, significantly worse: oscillations vs robustmpc: +1.797 (p 5.4e-68)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.265 (p 8.8e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.725 (p 1.9e-43)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.036 (p 3.4e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.021 (p 0.036)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.019 (p 0.2)

### all / tr05_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.149
* scenario norway_3g:train: -1.384 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.210 vs best competitor 11.464
* scenario belgium_4g:train: 7.098 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs festive: +0.061 (p 5.9e-05)
* secondary, significantly worse: longest stall s vs bola: +0.163 (p 0.028)
* secondary, significantly worse: longest stall s vs festive: +0.332 (p 0.0028)
* secondary, significantly worse: switches vs dashjs_throughput: +3.678 (p 6.3e-88)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.255 (p 0.043)
* secondary, significantly worse: switches vs hlsjs: +8.294 (p 4.3e-132)
* secondary, significantly worse: switches vs festive: +7.118 (p 4.4e-135)
* secondary, significantly worse: switches vs robustmpc: +3.370 (p 2e-70)
* secondary, significantly worse: switches vs pensieve_v12: +2.013 (p 5.5e-30)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.754 (p 2e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.233 (p 2.4e-89)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.468 (p 5.2e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.557 (p 8.3e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.244 (p 1.5e-85)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.226 (p 1.1e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.212 (p 2.5e-54)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.610 (p 2.6e-86)
* secondary, significantly worse: oscillations vs hlsjs: +4.059 (p 1.5e-122)
* secondary, significantly worse: oscillations vs festive: +3.970 (p 2.1e-122)
* secondary, significantly worse: oscillations vs robustmpc: +3.009 (p 9.9e-104)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.895 (p 1.9e-15)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.644 (p 2.9e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.197 (p 4.1e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.657 (p 3.4e-40)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.033 (p 0.00022)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.076 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.64)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.019 (p 0.13)

### all / tr05_xB: failed checks

* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.004
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.224
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.056
* scenario norway_3g:train: -1.384 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.986 vs best competitor 11.464
* scenario belgium_4g:train: 6.873 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.585 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.051 (p 0.00079)
* secondary, significantly worse: switches vs dashjs_throughput: +3.466 (p 8.1e-85)
* secondary, significantly worse: switches vs hlsjs: +8.082 (p 7.4e-132)
* secondary, significantly worse: switches vs festive: +6.907 (p 2.2e-134)
* secondary, significantly worse: switches vs robustmpc: +3.158 (p 5.3e-66)
* secondary, significantly worse: switches vs pensieve_v12: +1.801 (p 1.8e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.543 (p 3.5e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.215 (p 4.4e-83)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.450 (p 2.4e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.538 (p 3.6e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.226 (p 8.6e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.208 (p 8.8e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.193 (p 2e-48)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.338 (p 4.5e-79)
* secondary, significantly worse: oscillations vs hlsjs: +3.787 (p 1.1e-120)
* secondary, significantly worse: oscillations vs festive: +3.699 (p 3.4e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.737 (p 5e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.623 (p 1.7e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.372 (p 1.9e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.275 (p 2.3e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.735 (p 1e-46)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.037 (p 0.00012)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.023 (p 0.048)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.152 (p 0.1)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.043 (p 0.26)

### all / noow_xA: failed checks

* per-session easy vs bba0: won 23/37, median +0.265, p 0.079
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.016
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.396
* scenario norway_3g:train: -1.392 vs best competitor -1.244
* scenario norway_3g:metro: -5.985 vs best competitor -5.879
* scenario belgium_4g:train: 7.152 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.672 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.058 (p 0.00013)
* secondary, significantly worse: longest stall s vs festive: +0.234 (p 0.025)
* secondary, significantly worse: switches vs dashjs_throughput: +3.484 (p 1e-96)
* secondary, significantly worse: switches vs hlsjs: +8.099 (p 7.7e-133)
* secondary, significantly worse: switches vs festive: +6.924 (p 5.4e-136)
* secondary, significantly worse: switches vs robustmpc: +3.175 (p 3.9e-68)
* secondary, significantly worse: switches vs pensieve_v12: +1.818 (p 3.5e-28)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.560 (p 3.7e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.200 (p 7.3e-100)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.435 (p 1.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.524 (p 6.6e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.211 (p 2.4e-87)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.193 (p 2.2e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.179 (p 1.9e-55)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.307 (p 7.3e-81)
* secondary, significantly worse: oscillations vs hlsjs: +3.757 (p 2.4e-122)
* secondary, significantly worse: oscillations vs festive: +3.668 (p 3.5e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.706 (p 1.7e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.593 (p 3.6e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.341 (p 1.5e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.223 (p 1.4e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.683 (p 2.3e-46)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.025 (p 0.00056)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.003 (p 0.82)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.065 (p 0.12)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.060 (p 0.21)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.010 (p 0.07)

### all / noow_xB: failed checks

* per-session easy vs bba0: won 23/37, median +0.388, p 0.091
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.452
* scenario norway_3g:train: -1.386 vs best competitor -1.244
* scenario norway_3g:metro: -5.949 vs best competitor -5.879
* scenario belgium_4g:train: 6.818 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.591 vs best competitor 2.701
* scenario ireland_4g:train_B: 0.394 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.050 (p 0.0011)
* secondary, significantly worse: longest stall s vs festive: +0.257 (p 0.032)
* secondary, significantly worse: switches vs dashjs_throughput: +3.297 (p 4.3e-92)
* secondary, significantly worse: switches vs hlsjs: +7.912 (p 1.8e-132)
* secondary, significantly worse: switches vs festive: +6.737 (p 1.1e-135)
* secondary, significantly worse: switches vs robustmpc: +2.989 (p 2.4e-65)
* secondary, significantly worse: switches vs pensieve_v12: +1.631 (p 5.1e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.373 (p 6.4e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.188 (p 3.3e-94)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.424 (p 8.6e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.512 (p 5.6e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.200 (p 7.2e-86)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.181 (p 9e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.167 (p 1.8e-51)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.055 (p 5.4e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.504 (p 4.8e-121)
* secondary, significantly worse: oscillations vs festive: +3.415 (p 1.5e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.454 (p 9.9e-92)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.340 (p 2.6e-05)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.089 (p 0.0048)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.285 (p 2.5e-43)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.745 (p 1.2e-52)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.027 (p 6.8e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.013 (p 0.017)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.089 (p 0.12)

### all / oonly_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.021
* scenario norway_3g:train: -1.362 vs best competitor -1.244
* scenario norway_3g:metro: -5.981 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.948 vs best competitor 11.464
* scenario belgium_4g:train: 8.435 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.675 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.747 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.868 (p 3.8e-12)
* secondary, significantly worse: rebuffer s vs festive: +0.765 (p 1.7e-08)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.035 (p 1.9e-14)
* secondary, significantly worse: stall events vs bola: +0.146 (p 1.7e-07)
* secondary, significantly worse: stall events vs festive: +0.072 (p 0.00076)
* secondary, significantly worse: stall events vs robustmpc: +0.212 (p 2e-13)
* secondary, significantly worse: sessions with a stall vs bola: +0.119 (p 1e-13)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.080 (p 5.1e-07)
* secondary, significantly worse: sessions with a stall vs festive: +0.174 (p 7e-23)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.111 (p 1.1e-11)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.058 (p 0.00034)
* secondary, significantly worse: longest stall s vs bola: +0.829 (p 4.6e-17)
* secondary, significantly worse: longest stall s vs festive: +0.998 (p 1.2e-15)
* secondary, significantly worse: longest stall s vs robustmpc: +0.204 (p 2.7e-10)
* secondary, significantly worse: switches vs dashjs_throughput: +2.689 (p 1.6e-58)
* secondary, significantly worse: switches vs hlsjs: +7.305 (p 5.3e-129)
* secondary, significantly worse: switches vs festive: +6.130 (p 1.8e-132)
* secondary, significantly worse: switches vs robustmpc: +2.381 (p 1.9e-43)
* secondary, significantly worse: switches vs pensieve_v12: +1.024 (p 2.7e-10)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.766 (p 1.5e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.188 (p 5.2e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.423 (p 3.7e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.511 (p 1.3e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.199 (p 1.3e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.181 (p 5.6e-60)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.166 (p 4.5e-45)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.797 (p 4.1e-58)
* secondary, significantly worse: oscillations vs hlsjs: +3.247 (p 1.3e-117)
* secondary, significantly worse: oscillations vs festive: +3.158 (p 5.8e-117)
* secondary, significantly worse: oscillations vs robustmpc: +2.197 (p 4.4e-85)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.236 (p 3.4e-08)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.015 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.009 (p 0.58)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.083 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.44)

### all / oonly_xB: failed checks

* scenario norway_3g:train: -1.365 vs best competitor -1.244
* scenario norway_3g:metro: -5.944 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* scenario belgium_4g:train: 8.097 vs best competitor 8.808
* scenario ireland_4g:train_A: -5.695 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.538 (p 9.5e-10)
* secondary, significantly worse: rebuffer s vs festive: +0.434 (p 2.3e-06)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.705 (p 1.6e-11)
* secondary, significantly worse: stall events vs bola: +0.109 (p 1.3e-05)
* secondary, significantly worse: stall events vs festive: +0.035 (p 0.01)
* secondary, significantly worse: stall events vs robustmpc: +0.175 (p 5e-11)
* secondary, significantly worse: sessions with a stall vs bola: +0.111 (p 2e-12)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.072 (p 5.4e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.166 (p 3.1e-21)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.104 (p 1.7e-10)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.050 (p 0.0027)
* secondary, significantly worse: longest stall s vs bola: +0.590 (p 1.6e-14)
* secondary, significantly worse: longest stall s vs festive: +0.759 (p 1.4e-12)
* secondary, significantly worse: switches vs dashjs_throughput: +2.502 (p 2e-55)
* secondary, significantly worse: switches vs hlsjs: +7.117 (p 2.7e-128)
* secondary, significantly worse: switches vs festive: +5.942 (p 6.3e-132)
* secondary, significantly worse: switches vs robustmpc: +2.193 (p 2.4e-40)
* secondary, significantly worse: switches vs pensieve_v12: +0.836 (p 5.8e-07)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.578 (p 2e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.172 (p 2.7e-66)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.408 (p 2.4e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.496 (p 5.9e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.183 (p 2.1e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.165 (p 3.3e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.151 (p 3e-39)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.650 (p 1.2e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.099 (p 2.1e-116)
* secondary, significantly worse: oscillations vs festive: +3.010 (p 2.8e-115)
* secondary, significantly worse: oscillations vs robustmpc: +2.049 (p 8.8e-80)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.317 (p 4.7e-12)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.007 (p 0.71)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.001 (p 0.98)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.48)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| ow_xA | 4.076 | 11.012 | 5.485 | 1.440 | 9/10 | 4 | 24 | 3 |
| ow_xB | 4.085 | 10.961 | 5.452 | 1.511 | 9/10 | 4 | 24 | 1 |
| cz2_xA | 4.143 | 11.183 | 5.576 | 1.462 | 9/10 | 3 | 26 | 2 |
| cz2_xB | 4.171 | 11.104 | 5.547 | 1.580 | 9/10 | 3 | 23 | 4 |
| cz3_xA | 4.134 | 11.283 | 5.594 | 1.405 | 9/10 | 1 | 29 | 4 |
| cz3_xB | 4.163 | 11.189 | 5.566 | 1.524 | 9/10 | 3 | 25 | 2 |
| tr05_xA | 4.089 | 11.129 | 5.521 | 1.410 | 10/10 | 3 | 26 | 4 |
| tr05_xB | 4.145 | 11.038 | 5.562 | 1.501 | 9/10 | 5 | 24 | 2 |
| noow_xA | 4.145 | 11.012 | 5.542 | 1.533 | 9/10 | 4 | 25 | 3 |
| noow_xB | 4.079 | 10.972 | 5.454 | 1.493 | 8/10 | 5 | 24 | 2 |
| oonly_xA | 4.232 | 11.718 | 5.714 | 1.439 | 8/10 | 2 | 34 | 4 |
| oonly_xB | 4.294 | 11.726 | 5.757 | 1.531 | 9/10 | 1 | 34 | 2 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | ow_xA | ow_xB | cz2_xA | cz2_xB | cz3_xA | cz3_xB | tr05_xA | tr05_xB | noow_xA | noow_xB | oonly_xA | oonly_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 3.686 | 3.462 | 3.792 | 3.506 | 4.041 | 3.770 | 3.900 | 3.525 | 3.736 | 3.766 | 5.209 | 4.753 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 0.561 | 0.532 | 0.590 | 0.554 | 0.627 | 0.595 | 0.586 | 0.553 | 0.583 | 0.554 | 0.888 | 0.844 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.286 | 0.268 | 0.310 | 0.290 | 0.346 | 0.327 | 0.305 | 0.283 | 0.295 | 0.280 | 0.459 | 0.439 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 3.030 | 2.923 | 3.107 | 2.956 | 3.289 | 3.158 | 3.222 | 2.966 | 3.068 | 3.098 | 4.149 | 3.792 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 10.347 | 10.241 | 9.924 | 9.831 | 9.631 | 9.502 | 11.268 | 11.064 | 10.949 | 10.790 | 10.029 | 9.939 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.647 | 0.635 | 0.621 | 0.608 | 0.603 | 0.592 | 0.727 | 0.700 | 0.681 | 0.666 | 0.672 | 0.654 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.700 | 3.473 | 3.351 | 3.147 | 3.112 | 2.954 | 4.436 | 4.115 | 3.998 | 3.714 | 3.422 | 3.307 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 6.423 | 6.346 | 6.498 | 6.420 | 6.552 | 6.482 | 6.586 | 6.492 | 6.542 | 6.470 | 7.101 | 6.996 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 2.989 | 2.987 | 2.995 | 2.997 | 2.995 | 3.000 | 3.003 | 3.003 | 3.013 | 3.013 | 3.025 | 3.025 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | 0.465 | 0.628 | 0.457 | 0.685 | 0.276 | 0.493 | 0.329 | 0.645 | 0.499 | 0.412 | -0.436 | -0.058 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.252 | 2.256 | 2.264 | 2.272 | 2.259 | 2.268 | 2.252 | 2.265 | 2.278 | 2.271 | 2.297 | 2.308 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.429 | 3.450 | 3.522 | 3.564 | 3.530 | 3.570 | 3.362 | 3.445 | 3.465 | 3.413 | 3.561 | 3.640 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 2.135 | 2.180 | 2.281 | 2.348 | 2.324 | 2.385 | 1.907 | 2.045 | 2.103 | 2.082 | 2.217 | 2.332 |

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

### irish4g / cz2_xA: failed checks

* mean easy vs bba0: tie (+0.554, p 0.062)
* per-session easy vs bba0: won 18/26, median +0.444, p 0.086
* scenario ireland_4g:bus_A: 2.690 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.041 (p 0.009)
* secondary, significantly worse: sessions with a stall vs festive: +0.115 (p 1.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.177 (p 0.0061)
* secondary, significantly worse: longest stall s vs festive: +0.333 (p 0.00072)
* secondary, significantly worse: switches vs dashjs_throughput: +2.408 (p 2.8e-39)
* secondary, significantly worse: switches vs hlsjs: +7.646 (p 1.9e-91)
* secondary, significantly worse: switches vs festive: +6.519 (p 1.1e-91)
* secondary, significantly worse: switches vs robustmpc: +2.261 (p 9.9e-29)
* secondary, significantly worse: switches vs pensieve_v12: +1.158 (p 8.6e-10)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.553 (p 5.3e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.175 (p 3.6e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.468 (p 7.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.566 (p 1.6e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.190 (p 6.5e-48)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.194 (p 5.7e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.208 (p 9.6e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.647 (p 3.4e-36)
* secondary, significantly worse: oscillations vs hlsjs: +3.232 (p 2e-81)
* secondary, significantly worse: oscillations vs festive: +3.161 (p 4.6e-81)
* secondary, significantly worse: oscillations vs robustmpc: +2.164 (p 6.8e-57)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.285 (p 0.0059)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.369 (p 0.0002)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.330 (p 1.5e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.851 (p 4.8e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.057 (p 1.8e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.046 (p 9.4e-07)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.024 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.027 (p 0.13)

### irish4g / cz2_xB: failed checks

* mean easy vs bba0: tie (+0.476, p 0.09)
* per-session easy vs bba0: won 18/26, median +0.327, p 0.12
* scenario ireland_4g:bus_A: 2.632 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.095 (p 1.3e-06)
* secondary, significantly worse: longest stall s vs festive: +0.182 (p 0.024)
* secondary, significantly worse: switches vs dashjs_throughput: +2.315 (p 2e-38)
* secondary, significantly worse: switches vs hlsjs: +7.553 (p 3.5e-91)
* secondary, significantly worse: switches vs festive: +6.425 (p 1.2e-91)
* secondary, significantly worse: switches vs robustmpc: +2.168 (p 9.8e-27)
* secondary, significantly worse: switches vs pensieve_v12: +1.064 (p 1.4e-08)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.459 (p 5.7e-16)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.162 (p 3.8e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.456 (p 5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.553 (p 2.1e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.177 (p 4.8e-44)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.181 (p 1.5e-40)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.195 (p 5.4e-43)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.444 (p 1e-31)
* secondary, significantly worse: oscillations vs hlsjs: +3.029 (p 1.6e-80)
* secondary, significantly worse: oscillations vs festive: +2.958 (p 2.9e-80)
* secondary, significantly worse: oscillations vs robustmpc: +1.961 (p 7.5e-50)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.166 (p 0.031)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.407 (p 5.4e-34)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.929 (p 7.5e-35)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.054 (p 4.3e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.043 (p 9.8e-07)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.007 (p 0.74)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.027 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.081 (p 0.19)

### irish4g / cz3_xA: failed checks

* scenario ireland_4g:bus_A: 2.654 vs best competitor 2.701
* secondary, significantly worse: rebuffer s vs bola: +0.148 (p 0.0088)
* secondary, significantly worse: rebuffer s vs festive: +0.051 (p 0.011)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.228 (p 0.01)
* secondary, significantly worse: stall events vs robustmpc: +0.061 (p 0.018)
* secondary, significantly worse: sessions with a stall vs bola: +0.076 (p 9.2e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.151 (p 1.4e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.063 (p 0.0004)
* secondary, significantly worse: longest stall s vs bola: +0.360 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.515 (p 3.1e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +2.115 (p 1.3e-32)
* secondary, significantly worse: switches vs hlsjs: +7.353 (p 9.4e-91)
* secondary, significantly worse: switches vs festive: +6.225 (p 9.4e-91)
* secondary, significantly worse: switches vs robustmpc: +1.968 (p 8.2e-23)
* secondary, significantly worse: switches vs pensieve_v12: +0.864 (p 1.5e-06)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.259 (p 8.4e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.158 (p 9.8e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.451 (p 6.7e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.548 (p 2.6e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.173 (p 9.5e-43)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.176 (p 9.8e-42)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.190 (p 2.7e-42)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.408 (p 6.9e-29)
* secondary, significantly worse: oscillations vs hlsjs: +2.993 (p 4.6e-79)
* secondary, significantly worse: oscillations vs festive: +2.922 (p 2.3e-78)
* secondary, significantly worse: oscillations vs robustmpc: +1.925 (p 5e-50)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.275 (p 2.7e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.796 (p 2.7e-27)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.056 (p 3.5e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.045 (p 2.9e-05)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.45)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.020 (p 0.26)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.046 (p 0.36)
* secondary, worse mean (n.s.): oscillations vs pensieve_ctrl13: +0.131 (p 0.075)

### irish4g / cz3_xB: failed checks

* per-session easy vs bba0: won 17/26, median +0.327, p 0.069
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.048
* scenario ireland_4g:bus_A: 2.669 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.0009)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 1.4e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.014)
* secondary, significantly worse: longest stall s vs bola: +0.229 (p 0.0016)
* secondary, significantly worse: longest stall s vs festive: +0.384 (p 0.00031)
* secondary, significantly worse: switches vs dashjs_throughput: +1.986 (p 3.6e-31)
* secondary, significantly worse: switches vs hlsjs: +7.224 (p 1.5e-90)
* secondary, significantly worse: switches vs festive: +6.097 (p 6.9e-91)
* secondary, significantly worse: switches vs robustmpc: +1.839 (p 6.6e-20)
* secondary, significantly worse: switches vs pensieve_v12: +0.736 (p 3.2e-05)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.131 (p 2.5e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.147 (p 9.9e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.440 (p 1.2e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.538 (p 2.1e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.162 (p 4.4e-39)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.165 (p 1.1e-36)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.180 (p 4.1e-38)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.251 (p 2.2e-25)
* secondary, significantly worse: oscillations vs hlsjs: +2.836 (p 1.8e-79)
* secondary, significantly worse: oscillations vs festive: +2.764 (p 4.8e-79)
* secondary, significantly worse: oscillations vs robustmpc: +1.768 (p 5.5e-45)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.345 (p 4.2e-23)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.867 (p 3.2e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.051 (p 3.7e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.040 (p 8.5e-05)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.029 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)

### irish4g / tr05_xA: failed checks

* mean easy vs bba0: tie (+0.501, p 0.067)
* per-session easy vs bba0: won 14/26, median +0.120, p 0.17
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.149
* secondary, significantly worse: sessions with a stall vs bola: +0.036 (p 0.028)
* secondary, significantly worse: sessions with a stall vs festive: +0.110 (p 1.4e-08)
* secondary, significantly worse: longest stall s vs bola: +0.293 (p 0.0039)
* secondary, significantly worse: longest stall s vs festive: +0.448 (p 0.00015)
* secondary, significantly worse: switches vs dashjs_throughput: +3.753 (p 1.1e-59)
* secondary, significantly worse: switches vs hlsjs: +8.990 (p 6.1e-92)
* secondary, significantly worse: switches vs festive: +7.863 (p 2.4e-93)
* secondary, significantly worse: switches vs robustmpc: +3.605 (p 7.4e-51)
* secondary, significantly worse: switches vs pensieve_v12: +2.502 (p 5.2e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.897 (p 2.5e-39)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.282 (p 2.3e-63)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.575 (p 2.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.673 (p 3.9e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.297 (p 5.2e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.300 (p 1e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.314 (p 1.8e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.732 (p 4.9e-60)
* secondary, significantly worse: oscillations vs hlsjs: +4.317 (p 2.8e-85)
* secondary, significantly worse: oscillations vs festive: +4.246 (p 2.4e-85)
* secondary, significantly worse: oscillations vs robustmpc: +3.249 (p 2.4e-74)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.369 (p 1e-21)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.454 (p 9.1e-25)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.242 (p 2.4e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.763 (p 9.9e-28)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.049 (p 4.7e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.037 (p 0.00099)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.008 (p 0.44)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.087 (p 0.39)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.020 (p 0.5)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.022 (p 0.24)

### irish4g / tr05_xB: failed checks

* mean easy vs bba0: tie (+0.410, p 0.14)
* per-session easy vs bba0: won 16/26, median +0.143, p 0.27
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.224
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.056
* scenario ireland_4g:bus_A: 2.585 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 5.3e-06)
* secondary, significantly worse: longest stall s vs festive: +0.192 (p 0.03)
* secondary, significantly worse: switches vs dashjs_throughput: +3.549 (p 2.6e-58)
* secondary, significantly worse: switches vs hlsjs: +8.786 (p 1.3e-91)
* secondary, significantly worse: switches vs festive: +7.659 (p 4.7e-93)
* secondary, significantly worse: switches vs robustmpc: +3.402 (p 1.8e-48)
* secondary, significantly worse: switches vs pensieve_v12: +2.298 (p 8.7e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.693 (p 1.5e-36)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.254 (p 5.9e-58)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.548 (p 2.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.645 (p 6.6e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.269 (p 2.2e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.273 (p 2.5e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.287 (p 1e-58)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.412 (p 9.6e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.997 (p 2.1e-84)
* secondary, significantly worse: oscillations vs festive: +3.925 (p 1.9e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.929 (p 1.8e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.049 (p 4.2e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.134 (p 2.9e-19)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.336 (p 1.5e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.857 (p 2.3e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.048 (p 9.2e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.037 (p 0.00049)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.014 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.036 (p 0.3)

### irish4g / noow_xA: failed checks

* mean easy vs bba0: tie (+0.383, p 0.18)
* per-session easy vs bba0: won 14/26, median +0.120, p 0.44
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.396
* scenario ireland_4g:bus_A: 2.672 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.100 (p 1.6e-07)
* secondary, significantly worse: longest stall s vs bola: +0.139 (p 0.044)
* secondary, significantly worse: longest stall s vs festive: +0.294 (p 0.0044)
* secondary, significantly worse: switches vs dashjs_throughput: +3.434 (p 4.6e-67)
* secondary, significantly worse: switches vs hlsjs: +8.671 (p 1.8e-92)
* secondary, significantly worse: switches vs festive: +7.544 (p 1.9e-94)
* secondary, significantly worse: switches vs robustmpc: +3.286 (p 3.6e-48)
* secondary, significantly worse: switches vs pensieve_v12: +2.183 (p 1.4e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.578 (p 2.4e-39)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.235 (p 1.4e-69)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.528 (p 6.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.626 (p 1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.250 (p 1.6e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.254 (p 6.3e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.268 (p 8.1e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.295 (p 2.5e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.880 (p 2.9e-85)
* secondary, significantly worse: oscillations vs festive: +3.808 (p 3.7e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.812 (p 2.5e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.932 (p 4e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.017 (p 2.6e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.286 (p 1.2e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.807 (p 1.2e-33)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.038 (p 2e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.027 (p 0.00045)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.017 (p 0.67)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.025 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.012 (p 0.54)

### irish4g / noow_xB: failed checks

* mean easy vs bba0: tie (+0.344, p 0.23)
* per-session easy vs bba0: won 14/26, median +0.233, p 0.45
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.452
* scenario ireland_4g:bus_A: 2.591 vs best competitor 2.701
* scenario ireland_4g:train_B: 0.394 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.085 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.324 (p 0.007)
* secondary, significantly worse: switches vs dashjs_throughput: +3.275 (p 4.9e-64)
* secondary, significantly worse: switches vs hlsjs: +8.512 (p 3.7e-92)
* secondary, significantly worse: switches vs festive: +7.385 (p 2.4e-94)
* secondary, significantly worse: switches vs robustmpc: +3.127 (p 8.5e-47)
* secondary, significantly worse: switches vs pensieve_v12: +2.024 (p 3.9e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.419 (p 2.5e-36)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.220 (p 1.5e-65)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.513 (p 5.2e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.611 (p 7.3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.235 (p 2.2e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.239 (p 7.4e-61)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.253 (p 2.9e-61)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.010 (p 7.5e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.595 (p 1.2e-84)
* secondary, significantly worse: oscillations vs festive: +3.524 (p 1.6e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.527 (p 3.7e-65)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.647 (p 3.1e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.732 (p 9.6e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.357 (p 1.4e-40)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.878 (p 5.3e-38)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.039 (p 2.8e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.028 (p 7.7e-05)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.010 (p 0.55)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.169 (p 0.067)

### irish4g / oonly_xA: failed checks

* scenario ireland_4g:bus_A: 2.675 vs best competitor 2.701
* scenario ireland_4g:train_A: -5.747 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.317 (p 1.6e-16)
* secondary, significantly worse: rebuffer s vs festive: +1.220 (p 3.6e-14)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.397 (p 8e-18)
* secondary, significantly worse: stall events vs bola: +0.264 (p 7.8e-14)
* secondary, significantly worse: stall events vs festive: +0.215 (p 3.6e-09)
* secondary, significantly worse: stall events vs robustmpc: +0.322 (p 6.7e-19)
* secondary, significantly worse: sessions with a stall vs bola: +0.190 (p 1e-19)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.134 (p 5.1e-11)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.068 (p 0.00061)
* secondary, significantly worse: sessions with a stall vs festive: +0.264 (p 1.1e-29)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.176 (p 5.1e-17)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.068 (p 0.0014)
* secondary, significantly worse: longest stall s vs bola: +1.220 (p 4.1e-19)
* secondary, significantly worse: longest stall s vs festive: +1.375 (p 2.5e-19)
* secondary, significantly worse: longest stall s vs robustmpc: +0.469 (p 0.0018)
* secondary, significantly worse: switches vs dashjs_throughput: +2.514 (p 1e-35)
* secondary, significantly worse: switches vs hlsjs: +7.751 (p 5.7e-90)
* secondary, significantly worse: switches vs festive: +6.624 (p 1.1e-91)
* secondary, significantly worse: switches vs robustmpc: +2.366 (p 5.8e-28)
* secondary, significantly worse: switches vs pensieve_v12: +1.263 (p 1.1e-10)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.658 (p 9.6e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.226 (p 9.7e-50)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.520 (p 5.7e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.617 (p 4.2e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.241 (p 5.8e-57)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.245 (p 3.4e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.259 (p 3.6e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.719 (p 1e-36)
* secondary, significantly worse: oscillations vs hlsjs: +3.303 (p 4.4e-81)
* secondary, significantly worse: oscillations vs festive: +3.232 (p 4.4e-81)
* secondary, significantly worse: oscillations vs robustmpc: +2.236 (p 1.2e-58)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.356 (p 0.00039)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.441 (p 3.9e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.248 (p 0.0004)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.008 (p 0.66)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.65)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.026 (p 0.053)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.015 (p 0.35)

### irish4g / oonly_xB: failed checks

* scenario ireland_4g:train_A: -5.695 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.861 (p 8.8e-14)
* secondary, significantly worse: rebuffer s vs festive: +0.764 (p 3.6e-11)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.941 (p 1.9e-14)
* secondary, significantly worse: stall events vs bola: +0.220 (p 1e-11)
* secondary, significantly worse: stall events vs festive: +0.171 (p 1.7e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.278 (p 1.3e-15)
* secondary, significantly worse: sessions with a stall vs bola: +0.169 (p 3.1e-16)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.114 (p 2.5e-08)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.047 (p 0.016)
* secondary, significantly worse: sessions with a stall vs festive: +0.244 (p 8.6e-26)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.156 (p 5.4e-14)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.047 (p 0.031)
* secondary, significantly worse: longest stall s vs bola: +0.863 (p 1.9e-16)
* secondary, significantly worse: longest stall s vs festive: +1.019 (p 1.8e-15)
* secondary, significantly worse: longest stall s vs robustmpc: +0.112 (p 1.9e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +2.424 (p 3.8e-36)
* secondary, significantly worse: switches vs hlsjs: +7.661 (p 1.6e-89)
* secondary, significantly worse: switches vs festive: +6.534 (p 4.5e-92)
* secondary, significantly worse: switches vs robustmpc: +2.276 (p 2.5e-28)
* secondary, significantly worse: switches vs pensieve_v12: +1.173 (p 5.2e-09)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.568 (p 8.6e-17)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 1.5e-46)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.502 (p 9.8e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.599 (p 6.9e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.223 (p 4.1e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.227 (p 2.6e-49)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.241 (p 3.9e-51)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.603 (p 4e-35)
* secondary, significantly worse: oscillations vs hlsjs: +3.188 (p 3.4e-81)
* secondary, significantly worse: oscillations vs festive: +3.117 (p 5.7e-81)
* secondary, significantly worse: oscillations vs robustmpc: +2.120 (p 1.5e-56)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.241 (p 0.0055)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.325 (p 0.0003)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.353 (p 5.2e-07)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.026 (p 0.072)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.015 (p 0.47)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| ow_xA | 3.124 | 14.329 | 3.709 | 0.668 | 10/14 | 5 | 17 | 5 |
| ow_xB | 3.079 | 14.244 | 3.666 | 0.623 | 10/14 | 9 | 15 | 6 |
| cz2_xA | 3.171 | 14.366 | 3.732 | 0.762 | 10/14 | 6 | 17 | 3 |
| cz2_xB | 3.128 | 14.374 | 3.687 | 0.718 | 10/14 | 6 | 15 | 6 |
| cz3_xA | 3.206 | 14.396 | 3.736 | 0.860 | 10/14 | 5 | 16 | 4 |
| cz3_xB | 3.166 | 14.355 | 3.693 | 0.823 | 10/14 | 6 | 15 | 6 |
| tr05_xA | 3.128 | 14.329 | 3.706 | 0.686 | 10/14 | 5 | 17 | 8 |
| tr05_xB | 3.094 | 14.244 | 3.680 | 0.642 | 10/14 | 8 | 17 | 6 |
| noow_xA | 3.144 | 14.329 | 3.721 | 0.707 | 11/14 | 4 | 17 | 6 |
| noow_xB | 3.103 | 14.244 | 3.685 | 0.659 | 11/14 | 6 | 17 | 5 |
| oonly_xA | 3.301 | 14.497 | 3.785 | 1.042 | 10/14 | 5 | 14 | 7 |
| oonly_xB | 3.304 | 14.508 | 3.772 | 1.077 | 10/14 | 4 | 15 | 7 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | ow_xA | ow_xB | cz2_xA | cz2_xB | cz3_xA | cz3_xB | tr05_xA | tr05_xB | noow_xA | noow_xB | oonly_xA | oonly_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.005 | 3.024 | 2.996 | 3.024 | 3.023 | 3.044 | 3.025 | 2.988 | 3.024 | 3.032 | 3.271 | 3.196 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.554 | 0.571 | 0.557 | 0.571 | 0.564 | 0.581 | 0.564 | 0.581 | 0.574 | 0.585 | 0.654 | 0.633 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.249 | 0.260 | 0.253 | 0.260 | 0.256 | 0.266 | 0.249 | 0.263 | 0.260 | 0.266 | 0.277 | 0.294 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.370 | 3.383 | 3.361 | 3.383 | 3.377 | 3.395 | 3.363 | 3.340 | 3.379 | 3.389 | 3.495 | 3.497 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 8.896 | 8.609 | 8.754 | 8.394 | 8.640 | 8.273 | 9.066 | 8.837 | 9.125 | 8.882 | 8.588 | 8.201 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.344 | 0.342 | 0.337 | 0.328 | 0.327 | 0.321 | 0.359 | 0.360 | 0.354 | 0.349 | 0.335 | 0.324 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.467 | 3.253 | 3.349 | 3.087 | 3.246 | 2.969 | 3.630 | 3.457 | 3.602 | 3.415 | 3.228 | 3.014 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.095 | 5.053 | 5.132 | 5.089 | 5.166 | 5.126 | 5.121 | 5.075 | 5.131 | 5.088 | 5.349 | 5.318 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.622 | 2.611 | 2.626 | 2.618 | 2.629 | 2.620 | 2.621 | 2.608 | 2.626 | 2.619 | 2.642 | 2.639 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.333 | -0.392 | -0.280 | -0.342 | -0.264 | -0.319 | -0.343 | -0.351 | -0.326 | -0.373 | -0.340 | -0.285 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.593 | 1.588 | 1.602 | 1.597 | 1.607 | 1.602 | 1.594 | 1.591 | 1.605 | 1.598 | 1.631 | 1.633 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.780 | 2.737 | 2.835 | 2.800 | 2.879 | 2.845 | 2.769 | 2.734 | 2.790 | 2.754 | 2.966 | 2.980 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.092 | 2.054 | 2.161 | 2.143 | 2.224 | 2.204 | 2.050 | 2.015 | 2.082 | 2.055 | 2.297 | 2.331 |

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

### v3pool / cz2_xA: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.339, p 0.079)
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario norway_3g:train: -1.381 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* scenario belgium_4g:train: 7.410 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.215 (p 1.5e-26)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.633 (p 0.03)
* secondary, significantly worse: switches vs hlsjs: +6.561 (p 1.2e-39)
* secondary, significantly worse: switches vs festive: +5.287 (p 4.4e-41)
* secondary, significantly worse: switches vs robustmpc: +2.578 (p 2.6e-18)
* secondary, significantly worse: switches vs pensieve_v12: +0.702 (p 0.017)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.111 (p 2e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.228 (p 2.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.298 (p 1.1e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.114 (p 8.8e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.051 (p 3.4e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.080 (p 1.2e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.253 (p 5.7e-37)
* secondary, significantly worse: oscillations vs festive: +3.128 (p 1.6e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.239 (p 3.2e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.094 (p 0.00082)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.430 (p 7e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.024 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.58)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.093 (p 0.65)

### v3pool / cz2_xB: failed checks

* mean easy vs hlsjs: tie (+1.499, p 0.051)
* mean easy vs pensieve_ctrl13: tie (+0.346, p 0.051)
* scenario norway_3g:train: -1.379 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.027 vs best competitor 11.464
* scenario belgium_4g:train: 7.104 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +2.855 (p 4.9e-24)
* secondary, significantly worse: switches vs hlsjs: +6.201 (p 2.9e-39)
* secondary, significantly worse: switches vs festive: +4.927 (p 5.5e-40)
* secondary, significantly worse: switches vs robustmpc: +2.218 (p 3.8e-15)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.102 (p 3.7e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.219 (p 1.9e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.289 (p 9.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.106 (p 1.2e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.043 (p 2.8e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.817 (p 1e-21)
* secondary, significantly worse: oscillations vs hlsjs: +2.990 (p 4.8e-36)
* secondary, significantly worse: oscillations vs festive: +2.865 (p 2.4e-35)
* secondary, significantly worse: oscillations vs robustmpc: +1.976 (p 4.1e-25)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.137 (p 9.1e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.473 (p 4.9e-17)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.051 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.021 (p 0.39)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.115 (p 0.78)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.273 (p 0.18)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.343 (p 0.3)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.47)

### v3pool / cz3_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario norway_3g:train: -1.381 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* scenario belgium_4g:train: 7.472 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.100 (p 1.1e-24)
* secondary, significantly worse: switches vs hlsjs: +6.446 (p 2.1e-39)
* secondary, significantly worse: switches vs festive: +5.173 (p 7.9e-41)
* secondary, significantly worse: switches vs robustmpc: +2.464 (p 4.3e-17)
* secondary, significantly worse: switches vs pensieve_v12: +0.588 (p 0.048)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.101 (p 2.5e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.218 (p 2.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.288 (p 1.1e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.105 (p 9.3e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.042 (p 1.3e-09)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.976 (p 1e-21)
* secondary, significantly worse: oscillations vs hlsjs: +3.149 (p 2.3e-36)
* secondary, significantly worse: oscillations vs festive: +3.024 (p 6.2e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.135 (p 4.4e-26)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.059 (p 0.014)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.395 (p 1.8e-13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.051 (p 0.3)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.49)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.109 (p 0.74)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.519 (p 0.06)

### v3pool / cz3_xB: failed checks

* mean easy vs hlsjs: tie (+1.480, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.327, p 0.084)
* scenario norway_3g:train: -1.377 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.027 vs best competitor 11.464
* scenario belgium_4g:train: 7.111 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +2.734 (p 9.7e-22)
* secondary, significantly worse: switches vs hlsjs: +6.080 (p 4e-39)
* secondary, significantly worse: switches vs festive: +4.806 (p 5.2e-40)
* secondary, significantly worse: switches vs robustmpc: +2.097 (p 5.2e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.095 (p 2.4e-25)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.212 (p 1.6e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.282 (p 9.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.098 (p 5.6e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.035 (p 6.6e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.699 (p 7.7e-19)
* secondary, significantly worse: oscillations vs hlsjs: +2.872 (p 9.5e-36)
* secondary, significantly worse: oscillations vs festive: +2.747 (p 2.6e-35)
* secondary, significantly worse: oscillations vs robustmpc: +1.858 (p 4.5e-24)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.100 (p 0.0031)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.436 (p 1.8e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.072 (p 0.33)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.028 (p 0.25)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.127 (p 0.88)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.152 (p 0.32)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.221 (p 0.59)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.36)

### v3pool / tr05_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario norway_3g:train: -1.384 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.210 vs best competitor 11.464
* scenario belgium_4g:train: 7.098 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.526 (p 2.3e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.945 (p 0.0034)
* secondary, significantly worse: switches vs hlsjs: +6.872 (p 3.9e-40)
* secondary, significantly worse: switches vs festive: +5.599 (p 7.1e-42)
* secondary, significantly worse: switches vs robustmpc: +2.889 (p 6e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.014 (p 0.00059)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 2.3e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.250 (p 2.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.320 (p 3.6e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 2.2e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.074 (p 7.3e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.360 (p 1.3e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.533 (p 2.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.408 (p 4e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.519 (p 2.2e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.105 (p 0.00099)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.441 (p 3.5e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.053 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.010 (p 0.68)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.095 (p 0.64)
* secondary, worse mean (n.s.): switches vs bola: +0.031 (p 0.53)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_ctrl13: +0.002 (p 0.59)
* secondary, worse mean (n.s.): oscillations vs bola: +0.059 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.246 (p 0.098)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.46)

### v3pool / tr05_xB: failed checks

* mean easy vs hlsjs: tie (+1.369, p 0.053)
* mean easy vs pensieve_ctrl13: tie (+0.216, p 0.27)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.004
* scenario norway_3g:train: -1.384 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.986 vs best competitor 11.464
* scenario belgium_4g:train: 6.873 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.298 (p 9.3e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.716 (p 0.015)
* secondary, significantly worse: switches vs hlsjs: +6.644 (p 4.5e-40)
* secondary, significantly worse: switches vs festive: +5.370 (p 2.1e-41)
* secondary, significantly worse: switches vs robustmpc: +2.661 (p 6.1e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.785 (p 0.016)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 1.3e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.251 (p 2.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 6.2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.138 (p 1.3e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.075 (p 1.6e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.187 (p 1.2e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.360 (p 1.8e-37)
* secondary, significantly worse: oscillations vs festive: +3.235 (p 6e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.346 (p 1.5e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.151 (p 0.00038)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.487 (p 1.9e-17)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.016 (p 0.21)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.024 (p 0.32)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.072 (p 0.79)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_ctrl13: +0.002 (p 0.89)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.073 (p 0.32)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.7)

### v3pool / noow_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.016
* scenario norway_3g:train: -1.392 vs best competitor -1.244
* scenario norway_3g:metro: -5.985 vs best competitor -5.879
* scenario belgium_4g:train: 7.152 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.585 (p 5.3e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.003 (p 0.0022)
* secondary, significantly worse: switches vs hlsjs: +6.931 (p 1.8e-40)
* secondary, significantly worse: switches vs festive: +5.657 (p 1.1e-41)
* secondary, significantly worse: switches vs robustmpc: +2.948 (p 2.3e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.073 (p 0.00025)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.128 (p 1.5e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.245 (p 2.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.315 (p 3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.132 (p 1.4e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.069 (p 1.7e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.332 (p 7.9e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.505 (p 2.7e-38)
* secondary, significantly worse: oscillations vs festive: +3.381 (p 3.4e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.491 (p 1.5e-29)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.094 (p 0.0016)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.430 (p 6.1e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.051 (p 0.34)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.021 (p 0.41)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.111 (p 0.74)
* secondary, worse mean (n.s.): switches vs bola: +0.090 (p 0.39)
* secondary, worse mean (n.s.): oscillations vs bola: +0.031 (p 0.39)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.218 (p 0.12)

### v3pool / noow_xB: failed checks

* mean easy vs hlsjs: tie (+1.369, p 0.053)
* mean easy vs pensieve_ctrl13: tie (+0.216, p 0.27)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* scenario norway_3g:train: -1.386 vs best competitor -1.244
* scenario norway_3g:metro: -5.949 vs best competitor -5.879
* scenario belgium_4g:train: 6.818 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.343 (p 2.1e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.761 (p 0.0087)
* secondary, significantly worse: switches vs hlsjs: +6.689 (p 3.9e-40)
* secondary, significantly worse: switches vs festive: +5.415 (p 2.1e-41)
* secondary, significantly worse: switches vs robustmpc: +2.706 (p 5.7e-20)
* secondary, significantly worse: switches vs pensieve_v12: +0.830 (p 0.0043)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.123 (p 1.7e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.240 (p 2.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.310 (p 3.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.127 (p 5e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.064 (p 3.8e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.145 (p 1.8e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.318 (p 1.2e-37)
* secondary, significantly worse: oscillations vs festive: +3.194 (p 2.5e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.304 (p 4.7e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.138 (p 3.1e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.474 (p 5.2e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.060 (p 0.27)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.028 (p 0.26)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.121 (p 0.86)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.031 (p 0.38)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.47)

### v3pool / oonly_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.021
* scenario norway_3g:train: -1.362 vs best competitor -1.244
* scenario norway_3g:metro: -5.981 vs best competitor -5.879
* scenario belgium_4g:bicycle: 10.948 vs best competitor 11.464
* scenario belgium_4g:train: 8.435 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.048 (p 2e-24)
* secondary, significantly worse: switches vs hlsjs: +6.394 (p 3.5e-39)
* secondary, significantly worse: switches vs festive: +5.121 (p 4.3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.412 (p 7.7e-17)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.109 (p 2.1e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.226 (p 1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.296 (p 3.6e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.112 (p 5.8e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.050 (p 8e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.958 (p 7.7e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.131 (p 1.2e-37)
* secondary, significantly worse: oscillations vs festive: +3.007 (p 5.4e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.118 (p 1.1e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.213 (p 9.8e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.298 (p 0.85)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.038 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.007 (p 0.8)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.032 (p 0.67)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.227 (p 0.69)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.467 (p 0.079)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.536 (p 0.096)

### v3pool / oonly_xB: failed checks

* scenario norway_3g:train: -1.365 vs best competitor -1.244
* scenario norway_3g:metro: -5.944 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* scenario belgium_4g:train: 8.097 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.055 (p 0.024)
* secondary, significantly worse: switches vs dashjs_throughput: +2.661 (p 1.1e-20)
* secondary, significantly worse: switches vs hlsjs: +6.007 (p 1.2e-38)
* secondary, significantly worse: switches vs festive: +4.734 (p 3.4e-40)
* secondary, significantly worse: switches vs robustmpc: +2.024 (p 2.5e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.098 (p 1.8e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.215 (p 7.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.285 (p 6.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.102 (p 3e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.039 (p 2.3e-09)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.744 (p 4.9e-20)
* secondary, significantly worse: oscillations vs hlsjs: +2.917 (p 2.3e-36)
* secondary, significantly worse: oscillations vs festive: +2.792 (p 1.7e-35)
* secondary, significantly worse: oscillations vs robustmpc: +1.903 (p 1.1e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.244 (p 7.5e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.223 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.83)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.024 (p 0.31)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.033 (p 0.61)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.229 (p 0.67)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.080 (p 0.38)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.149 (p 0.82)
