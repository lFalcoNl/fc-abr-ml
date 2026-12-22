# v4 development run v4_d24

Sessions: 879 (easy 37, medium 507, hard 335), 24 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 10.967 | 3.425 | -0.021 | 2.429 |
| bola | 10.122 | 3.954 | 1.006 | 3.090 |
| dashjs_dynamic | 9.694 | 2.813 | -0.228 | 1.943 |
| bba0 | 11.608 | -5.703 | -9.036 | -6.245 |
| hlsjs | 9.730 | 1.092 | -2.265 | 0.176 |
| festive | 4.319 | 1.050 | -0.849 | 0.464 |
| robustmpc | 10.555 | 4.003 | 0.804 | 3.060 |
| pensieve_v12 | 10.483 | 3.277 | 0.162 | 2.393 |
| pensieve_ctrl13 | 10.722 | 3.243 | 0.150 | 2.379 |
| h10s2_xA | 12.370 | **5.175** | 1.496 | 4.076 |
| cz2_xA | 12.147 | 5.099 | 1.597 | 4.061 |
| cz2_xB | 12.124 | 5.046 | 1.578 | 4.022 |
| h8s2_xA | **12.405** | 5.151 | **1.694** | **4.139** |
| h8s2_xB | 12.354 | 5.125 | 1.617 | 4.092 |
| h10s2_xB | 12.360 | 5.148 | 1.590 | 4.095 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=6) | belgium_4g:bus (easy, n=5) | belgium_4g:tram (medium, n=6) | ireland_5g:static (medium, n=41) | norway_3g:bus (medium, n=11) | norway_3g:train (hard, n=19) | ireland_5g:driving (hard, n=37) | norway_3g:ferry (hard, n=21) | norway_3g:metro (hard, n=14) | norway_3g:car (hard, n=3) | belgium_4g:bicycle (medium, n=4) | belgium_4g:foot (medium, n=9) | belgium_4g:train (medium, n=6) | norway_3g:tram (medium, n=107) | ireland_4g:static_B (easy, n=8) | ireland_4g:pedestrian_B (easy, n=18) | ireland_4g:bus_B (medium, n=12) | ireland_4g:car_B (medium, n=75) | ireland_4g:car_A (medium, n=236) | ireland_4g:bus_A (hard, n=17) | ireland_4g:static_A (hard, n=50) | ireland_4g:train_B (hard, n=18) | ireland_4g:pedestrian_A (hard, n=114) | ireland_4g:train_A (hard, n=42) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 13.396 | 13.690 | 10.827 | 11.298 | -1.382 | -2.177 | 5.287 | -3.356 | -6.480 | -1.321 | 10.591 | 11.957 | 7.374 | -1.602 | 14.352 | 7.896 | 5.911 | 8.068 | 2.223 | 1.176 | 0.700 | -1.038 | 2.086 | -6.437 |
| bola | 12.101 | 12.802 | 9.694 | 9.929 | 0.301 | -1.063 | 4.730 | -2.214 | -5.174 | 0.631 | 10.201 | 11.285 | 5.340 | -0.637 | 13.461 | 7.235 | 5.536 | 7.379 | 3.431 | 2.825 | 1.896 | 0.476 | 2.967 | -4.530 |
| dashjs_dynamic | 12.206 | 13.028 | 9.515 | 9.591 | -1.286 | -2.043 | 4.272 | -3.356 | -6.480 | -1.321 | 9.786 | 10.885 | 4.497 | -1.602 | 13.105 | 6.415 | 4.680 | 6.763 | 1.838 | 1.021 | 0.623 | -0.594 | 1.766 | -6.423 |
| bba0 | 13.430 | 13.978 | 10.864 | 10.825 | -10.263 | -28.790 | 5.154 | -21.758 | -39.011 | -10.943 | 11.354 | 12.512 | 7.569 | -38.672 | 13.862 | 9.340 | 5.549 | 7.623 | 0.036 | -2.914 | -4.716 | -4.736 | -5.091 | -16.285 |
| hlsjs | 12.693 | 13.070 | 7.354 | 9.713 | -1.567 | -3.592 | 0.860 | -5.177 | -7.145 | -0.162 | 7.897 | 9.588 | 4.689 | -2.377 | 12.765 | 6.466 | -0.338 | 4.427 | -0.386 | 1.155 | 0.078 | -1.994 | -0.443 | -10.721 |
| festive | 4.836 | 4.772 | 3.864 | 2.510 | 0.142 | -1.710 | 1.865 | -2.075 | -5.535 | 0.578 | 4.517 | 4.337 | 1.408 | -0.795 | 4.941 | 3.744 | 2.364 | 2.981 | 0.730 | 1.360 | 1.157 | -0.355 | 0.483 | -7.883 |
| robustmpc | 12.905 | 12.273 | 9.563 | 10.635 | -0.071 | -1.162 | 4.600 | -2.453 | -5.781 | 0.455 | 9.984 | 11.019 | 6.268 | -0.793 | 13.757 | 7.872 | 5.920 | 7.514 | 3.434 | 1.951 | 1.642 | 0.403 | 2.881 | -4.725 |
| pensieve_v12 | 14.031 | 13.916 | 10.409 | 10.865 | 0.281 | -0.912 | 4.030 | -1.958 | -4.951 | 0.238 | 11.201 | 11.795 | 8.828 | -0.680 | 14.191 | 6.699 | 5.588 | 7.376 | 1.691 | 0.333 | 1.016 | -1.019 | 2.319 | -6.438 |
| pensieve_ctrl13 | 14.091 | 13.947 | 10.034 | 10.172 | 0.196 | -0.990 | 3.936 | -1.897 | -5.312 | 0.374 | 11.506 | 11.281 | 8.916 | -0.654 | 14.242 | 7.139 | 5.092 | 7.495 | 1.740 | 0.644 | 1.284 | -0.291 | 2.324 | -7.108 |
| h10s2_xA | 14.576 | 14.239 | 11.703 | 12.439 | 0.731 | -1.096 | 6.105 | -1.688 | -5.552 | 0.777 | 12.080 | 13.031 | 7.418 | -0.584 | 14.882 | 9.999 | 7.368 | 9.535 | 4.594 | 2.560 | 2.186 | 1.574 | 3.488 | -4.090 |
| cz2_xA | 14.481 | 14.217 | 11.726 | 12.597 | 0.669 | -0.936 | 6.123 | -1.652 | -5.240 | 0.798 | 11.526 | 12.918 | 7.618 | -0.587 | 14.882 | 9.579 | 7.240 | 9.296 | 4.500 | 2.881 | 2.143 | 0.907 | 3.792 | -4.118 |
| cz2_xB | 14.481 | 14.176 | 11.740 | 12.469 | 0.584 | -0.899 | 5.842 | -1.608 | -5.383 | 0.784 | 11.388 | 12.921 | 7.213 | -0.611 | 14.821 | 9.571 | 6.972 | 9.266 | 4.456 | 2.990 | 2.151 | 1.367 | 3.738 | -4.114 |
| h8s2_xA | 14.576 | 14.264 | 11.696 | 12.419 | 0.707 | -1.055 | 6.164 | -1.564 | -5.327 | 0.772 | 12.125 | 13.017 | 7.364 | -0.583 | 14.882 | 10.063 | 7.385 | 9.510 | 4.554 | 2.564 | 2.192 | 1.627 | 3.912 | -3.900 |
| h8s2_xB | 14.576 | 14.255 | 11.733 | 12.519 | 0.632 | -0.965 | 5.951 | -1.594 | -5.428 | 0.808 | 12.110 | 12.916 | 7.478 | -0.602 | 14.867 | 9.968 | 7.408 | 9.459 | 4.509 | 3.125 | 2.226 | 0.701 | 3.834 | -3.977 |
| h10s2_xB | 14.576 | 14.255 | 11.740 | 12.485 | 0.624 | -0.966 | 5.925 | -1.800 | -5.391 | 0.777 | 12.095 | 12.959 | 7.473 | -0.615 | 14.867 | 9.980 | 7.385 | 9.470 | 4.567 | 2.936 | 2.211 | 0.626 | 3.847 | -3.989 |

h10s2_xA: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train, ireland_4g:bus_A)
cz2_xA: above the best competitor in 21/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train)
cz2_xB: above the best competitor in 21/24 scenarios (not in: norway_3g:metro, belgium_4g:bicycle, belgium_4g:train)
h8s2_xA: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train, ireland_4g:bus_A)
h8s2_xB: above the best competitor in 21/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train)
h10s2_xB: above the best competitor in 21/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train)

## h10s2_xA minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.647 | [+1.448, +1.827] | 755/879 | 2.1e-56 | 2.1e-109 | BETTER |
| pooled | bola | +0.986 | [+0.816, +1.140] | 673/879 | 9.8e-31 | 6.4e-65 | BETTER |
| pooled | dashjs_dynamic | +2.132 | [+1.939, +2.309] | 806/879 | 1.1e-86 | 1.3e-126 | BETTER |
| pooled | bba0 | +10.320 | [+9.280, +11.384] | 746/879 | 4.2e-68 | 9.7e-109 | BETTER |
| pooled | hlsjs | +3.899 | [+3.419, +4.409] | 750/879 | 1.1e-45 | 2.4e-101 | BETTER |
| pooled | festive | +3.612 | [+3.328, +3.894] | 774/879 | 6.9e-104 | 1.4e-111 | BETTER |
| pooled | robustmpc | +1.016 | [+0.836, +1.165] | 748/879 | 3.4e-31 | 5.1e-89 | BETTER |
| pooled | pensieve_v12 | +1.682 | [+1.384, +1.990] | 723/879 | 1.6e-25 | 6.6e-71 | BETTER |
| pooled | pensieve_ctrl13 | +1.697 | [+1.394, +2.006] | 716/879 | 6e-26 | 1.3e-63 | BETTER |
| easy | dashjs_throughput | +1.403 | [+1.050, +1.746] | 32/37 | 4e-09 | 1.1e-08 | BETTER |
| easy | bola | +2.247 | [+1.803, +2.734] | 37/37 | 4.5e-11 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.676 | [+2.156, +3.195] | 37/37 | 6.6e-12 | 1.9e-11 | BETTER |
| easy | bba0 | +0.762 | [+0.391, +1.163] | 29/37 | 0.0006 | 0.0004 | BETTER |
| easy | hlsjs | +2.640 | [+1.755, +3.623] | 31/37 | 4.2e-06 | 1.1e-06 | BETTER |
| easy | festive | +8.051 | [+7.278, +8.780] | 37/37 | 3.5e-21 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.814 | [+1.484, +2.153] | 35/37 | 2.4e-12 | 9e-11 | BETTER |
| easy | pensieve_v12 | +1.887 | [+1.036, +2.879] | 34/37 | 0.0004 | 2.2e-06 | BETTER |
| easy | pensieve_ctrl13 | +1.648 | [+0.874, +2.526] | 32/37 | 0.0005 | 3.1e-05 | BETTER |
| medium | dashjs_throughput | +1.750 | [+1.569, +1.947] | 437/507 | 9.2e-56 | 2e-65 | BETTER |
| medium | bola | +1.221 | [+1.053, +1.394] | 400/507 | 7.9e-38 | 1.1e-45 | BETTER |
| medium | dashjs_dynamic | +2.362 | [+2.174, +2.560] | 472/507 | 5.6e-84 | 1.1e-76 | BETTER |
| medium | bba0 | +10.878 | [+9.499, +12.325] | 432/507 | 7.5e-42 | 3.3e-65 | BETTER |
| medium | hlsjs | +4.083 | [+3.471, +4.745] | 425/507 | 1.2e-31 | 1.2e-58 | BETTER |
| medium | festive | +4.125 | [+3.763, +4.485] | 451/507 | 8.3e-78 | 4.8e-69 | BETTER |
| medium | robustmpc | +1.172 | [+1.025, +1.323] | 436/507 | 8.6e-44 | 3.6e-54 | BETTER |
| medium | pensieve_v12 | +1.898 | [+1.504, +2.334] | 411/507 | 9.3e-18 | 2.6e-39 | BETTER |
| medium | pensieve_ctrl13 | +1.932 | [+1.542, +2.370] | 407/507 | 2.2e-18 | 2.2e-34 | BETTER |
| hard | dashjs_throughput | +1.517 | [+1.077, +1.878] | 286/335 | 1.1e-12 | 7.8e-41 | BETTER |
| hard | bola | +0.490 | [+0.135, +0.770] | 236/335 | 0.0029 | 1.1e-14 | BETTER |
| hard | dashjs_dynamic | +1.724 | [+1.301, +2.058] | 297/335 | 1.6e-16 | 9.6e-46 | BETTER |
| hard | bba0 | +10.532 | [+8.883, +12.247] | 285/335 | 6.3e-28 | 3.6e-43 | BETTER |
| hard | hlsjs | +3.761 | [+2.922, +4.758] | 294/335 | 1.3e-14 | 1e-39 | BETTER |
| hard | festive | +2.345 | [+1.896, +2.786] | 286/335 | 1.7e-21 | 1.4e-36 | BETTER |
| hard | robustmpc | +0.692 | [+0.281, +0.978] | 277/335 | 0.00023 | 5.7e-31 | BETTER |
| hard | pensieve_v12 | +1.334 | [+0.820, +1.773] | 278/335 | 1.2e-07 | 7e-29 | BETTER |
| hard | pensieve_ctrl13 | +1.346 | [+0.827, +1.795] | 277/335 | 1.1e-07 | 1.7e-27 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 2.429 | 0.983 | -3.785 | -12.951 |
| bola | 3.090 | 2.468 | -1.305 | -9.623 |
| dashjs_dynamic | 1.943 | 1.102 | -3.252 | -12.443 |
| bba0 | -6.245 | 1.072 | -37.615 | -54.086 |
| hlsjs | 0.176 | 0.243 | -10.333 | -22.702 |
| festive | 0.464 | 1.255 | -2.842 | -12.315 |
| robustmpc | 3.060 | 1.802 | -1.635 | -9.358 |
| pensieve_v12 | 2.393 | 0.556 | -3.289 | -13.581 |
| pensieve_ctrl13 | 2.379 | 0.728 | -4.125 | -13.843 |
| h10s2_xA | 4.076 | 2.505 | -1.232 | -9.427 |
| cz2_xA | 4.061 | 2.520 | -1.258 | -8.676 |
| cz2_xB | 4.022 | 2.496 | -1.189 | -8.487 |
| h8s2_xA | 4.139 | 2.593 | -1.226 | -8.983 |
| h8s2_xB | 4.092 | 2.635 | -1.215 | -9.113 |
| h10s2_xB | 4.095 | 2.605 | -1.242 | -8.997 |

h10s2_xA CVaR10 minus each competitor's: dashjs_throughput +3.524, bola +0.196, dashjs_dynamic +3.016, bba0 +44.659, hlsjs +13.275, festive +2.888, robustmpc -0.069, pensieve_v12 +4.155, pensieve_ctrl13 +4.417

## Every benchmark metric, pooled (mean per session; last columns: h10s2_xA vs the strongest competitor bola, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | h10s2_xA | cz2_xA | cz2_xB | h8s2_xA | h8s2_xB | h10s2_xB | diff vs bola | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.429 | 3.090 | 1.943 | -6.245 | 0.176 | 0.464 | 3.060 | 2.393 | 2.379 | 4.076 | 4.061 | 4.022 | 4.139 | 4.092 | 4.095 | +0.986 | 8.2e-65 | better |
| QoE mu 4.3 | 4.972 | 4.226 | 4.265 | 2.125 | 3.616 | 1.863 | 4.304 | 4.465 | 4.641 | 5.311 | 5.178 | 5.126 | 5.330 | 5.289 | 5.288 | +1.085 | 3.2e-90 | better |
| QoE mu 50 | -4.961 | -0.211 | -4.804 | -30.568 | -9.819 | -3.603 | -0.557 | -3.628 | -4.194 | 0.486 | 0.817 | 0.813 | 0.678 | 0.615 | 0.631 | +0.698 | 1.3e-35 | better |
| log QoE | 2.039 | 2.039 | 1.978 | -0.105 | 1.521 | 1.493 | 1.981 | 1.586 | 1.645 | 2.105 | 2.109 | 2.106 | 2.119 | 2.120 | 2.116 | +0.066 | 5.8e-17 | better |
| HD QoE | 8.562 | 8.061 | 8.066 | 2.878 | 6.527 | 4.657 | 7.842 | 6.435 | 6.377 | 8.771 | 8.617 | 8.608 | 8.813 | 8.828 | 8.824 | +0.710 | 3.8e-63 | better |
| P.1203 O46 MOS | 2.927 | 2.847 | 2.915 | 2.730 | 2.677 | 2.378 | 2.778 | 2.515 | 2.493 | 2.919 | 2.890 | 2.885 | 2.922 | 2.924 | 2.926 | +0.073 | 2.3e-37 | better |
| bitrate Mb/s | 6.274 | 5.489 | 5.932 | 6.857 | 5.017 | 2.542 | 5.111 | 5.601 | 5.862 | 6.492 | 6.115 | 6.045 | 6.470 | 6.399 | 6.414 | +1.003 | 2.1e-137 | better |
| bandwidth utilization | 0.575 | 0.519 | 0.555 | 0.898 | 0.453 | 0.329 | 0.475 | 0.418 | 0.471 | 0.622 | 0.562 | 0.557 | 0.617 | 0.612 | 0.616 | +0.103 | 2.6e-132 | better |
| HD share (>= 3 Mb/s) | 58.7% | 53.7% | 57.6% | 73.6% | 49.4% | 30.7% | 50.2% | 40.2% | 37.2% | 57.4% | 54.1% | 54.0% | 57.1% | 57.3% | 57.5% | +0.037 | 2.2e-40 | better |
| rebuffer s | 5.381 | 3.272 | 4.455 | 33.568 | 11.963 | 4.375 | 3.130 | 7.192 | 7.987 | 3.687 | 3.190 | 3.139 | 3.502 | 3.526 | 3.507 | +0.415 | 3.3e-07 | worse |
| stall events | 1.089 | 0.521 | 0.817 | 5.877 | 2.240 | 0.817 | 0.513 | 1.321 | 1.560 | 0.619 | 0.537 | 0.528 | 0.611 | 0.598 | 0.601 | +0.098 | 1.8e-06 | worse |
| sessions with a stall | 35.7% | 22.4% | 26.4% | 65.2% | 36.3% | 27.5% | 24.5% | 31.5% | 36.3% | 32.3% | 27.4% | 27.6% | 32.0% | 30.7% | 31.3% | +0.099 | 1.9e-13 | worse |
| rebuffer ratio | 0.021 | 0.012 | 0.017 | 0.112 | 0.043 | 0.017 | 0.012 | 0.028 | 0.032 | 0.014 | 0.012 | 0.012 | 0.013 | 0.013 | 0.013 | +0.002 | 1.9e-07 | worse |
| startup s | 5.270 | 1.486 | 5.270 | 1.486 | 2.442 | 1.486 | 2.081 | 1.486 | 1.486 | 1.486 | 1.486 | 1.486 | 1.486 | 1.486 | 1.486 | +0.000 | 1 | tie |
| switches | 6.813 | 11.174 | 9.985 | 23.197 | 2.281 | 5.868 | 7.018 | 8.430 | 8.697 | 12.218 | 9.553 | 9.273 | 11.900 | 11.510 | 11.846 | +1.044 | 6.4e-07 | worse |
| smoothness penalty | 0.367 | 0.845 | 0.813 | 1.655 | 0.137 | 0.164 | 0.349 | 0.375 | 0.390 | 0.727 | 0.527 | 0.512 | 0.703 | 0.670 | 0.689 | -0.118 | 1 | tie |
| QoE part: utility (Mb/s) | 6.274 | 5.489 | 5.932 | 6.857 | 5.017 | 2.542 | 5.111 | 5.601 | 5.862 | 6.492 | 6.115 | 6.045 | 6.470 | 6.399 | 6.414 | +1.003 | 2.1e-137 | better |
| QoE part: stall penalty | 3.478 | 1.554 | 3.175 | 11.446 | 4.704 | 1.914 | 1.702 | 2.833 | 3.093 | 1.689 | 1.527 | 1.510 | 1.629 | 1.637 | 1.630 | +0.135 | 3.3e-07 | worse |
| QoE part: smoothness penalty | 0.367 | 0.845 | 0.813 | 1.655 | 0.137 | 0.164 | 0.349 | 0.375 | 0.390 | 0.727 | 0.527 | 0.512 | 0.703 | 0.670 | 0.689 | -0.118 | 1 | tie |
| P.1203 O35 audiovisual quality | 3.296 | 3.067 | 3.216 | 3.056 | 3.169 | 2.525 | 2.998 | 2.818 | 2.822 | 3.173 | 3.136 | 3.128 | 3.176 | 3.175 | 3.177 | +0.106 | 5.5e-62 | better |
| P.1203 O23 stalling quality | 4.178 | 4.391 | 4.273 | 3.308 | 3.988 | 4.295 | 4.384 | 4.162 | 4.096 | 4.339 | 4.378 | 4.380 | 4.344 | 4.349 | 4.348 | -0.051 | 7.7e-10 | worse |
| stalls per minute | 0.333 | 0.159 | 0.250 | 1.797 | 0.685 | 0.250 | 0.157 | 0.404 | 0.477 | 0.189 | 0.164 | 0.161 | 0.187 | 0.183 | 0.184 | +0.030 | 3.3e-06 | worse |
| longest stall s | 6.868 | 3.041 | 6.539 | 9.931 | 5.550 | 3.354 | 3.518 | 4.447 | 4.791 | 3.316 | 3.024 | 3.033 | 3.255 | 3.241 | 3.231 | +0.275 | 2.4e-07 | worse |
| p10 segment bitrate Mb/s | 3.389 | 2.172 | 3.060 | 2.954 | 4.489 | 0.369 | 2.115 | 2.530 | 2.480 | 3.272 | 3.306 | 3.261 | 3.286 | 3.296 | 3.278 | +1.100 | 2.7e-12 | better |
| lowest-rung share | 5.8% | 9.5% | 5.5% | 20.8% | 10.7% | 9.5% | 11.9% | 13.5% | 15.7% | 13.1% | 12.3% | 12.6% | 13.0% | 13.3% | 13.5% | +0.035 | 2.8e-56 | worse |
| mean switch size (rungs) | 0.998 | 1.478 | 1.225 | 2.722 | 1.971 | 0.998 | 1.363 | 1.559 | 1.686 | 1.884 | 1.946 | 1.888 | 1.890 | 1.813 | 1.810 | +0.407 | 3.4e-41 | worse |
| oscillations | 1.504 | 4.584 | 4.378 | 17.327 | 0.118 | 0.208 | 1.077 | 3.109 | 3.363 | 5.250 | 3.383 | 3.101 | 5.010 | 4.618 | 4.857 | +0.667 | 2e-05 | worse |
| data downloaded MB | 153.866 | 134.613 | 145.467 | 168.154 | 123.030 | 62.331 | 125.341 | 137.370 | 143.771 | 159.205 | 149.963 | 148.242 | 158.677 | 156.938 | 157.309 | +24.592 | 2.1e-137 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.426 | 11.775 | 11.636 | 9.051 | 11.841 | 12.514 | 11.922 | 12.210 | 11.898 | 11.220 | 11.555 | 11.581 | 11.251 | 11.289 | 11.264 | -0.555 | 2.8e-104 | worse |
| decision time ms | 0.012 | 0.014 | 0.016 | 0.011 | 0.013 | 0.013 | 1.412 | 0.305 | 0.296 | 30.124 | 14.709 | 14.693 | 18.263 | 18.268 | 30.155 | +30.110 | 5.6e-144 | worse |

## Per part: mean QoE / share of sessions with a stall / rebuffer s

| controller | v1_val (n=73) | external (n=126) | v1_test (n=90) | irish4g (n=590) |
|---|---|---|---|---|
| dashjs_throughput | 3.867 / 0.315 / 3.34 | 0.181 / 0.206 / 1.29 | 4.096 / 0.267 / 6.52 | 2.477 / 0.408 / 6.33 |
| bola | 3.710 / 0.315 / 2.77 | 0.844 / 0.175 / 1.03 | 4.135 / 0.189 / 4.93 | 3.334 / 0.229 / 3.56 |
| dashjs_dynamic | 3.040 / 0.288 / 3.14 | -0.058 / 0.198 / 1.23 | 3.408 / 0.211 / 6.02 | 2.012 / 0.283 / 5.07 |
| bba0 | -6.956 / 0.616 / 36.38 | -31.226 / 0.881 / 96.78 | -3.753 / 0.544 / 30.49 | -1.202 / 0.624 / 20.19 |
| hlsjs | 1.050 / 0.315 / 9.71 | -0.859 / 0.333 / 5.53 | 2.715 / 0.322 / 9.73 | -0.098 / 0.381 / 13.96 |
| festive | 1.036 / 0.288 / 3.17 | -0.155 / 0.230 / 1.36 | 0.245 / 0.256 / 6.36 | 0.559 / 0.286 / 4.87 |
| robustmpc | 3.647 / 0.274 / 2.61 | 0.729 / 0.222 / 0.89 | 4.247 / 0.211 / 4.32 | 3.304 / 0.251 / 3.49 |
| pensieve_v12 | 4.234 / 0.233 / 4.08 | 1.041 / 0.143 / 1.31 | 4.198 / 0.278 / 7.45 | 2.179 / 0.368 / 8.79 |
| pensieve_ctrl13 | 4.028 / 0.301 / 4.63 | 1.040 / 0.159 / 1.57 | 3.927 / 0.267 / 7.39 | 2.225 / 0.429 / 9.86 |
| cz2_xA | 4.976 / 0.260 / 2.80 | 1.153 / 0.190 / 1.00 | 5.467 / 0.233 / 4.11 | 4.355 / 0.300 / 3.57 |
| cz2_xB | 4.878 / 0.315 / 2.79 | 1.109 / 0.198 / 1.07 | 5.356 / 0.244 / 4.31 | 4.335 / 0.293 / 3.45 |
| h8s2_xA | 4.973 / 0.274 / 2.89 | 1.171 / 0.222 / 1.01 | 5.398 / 0.267 / 4.51 | 4.477 / 0.354 / 3.96 |
| h8s2_xB | 4.937 / 0.329 / 2.84 | 1.152 / 0.214 / 1.09 | 5.376 / 0.278 / 4.48 | 4.420 / 0.329 / 3.99 |
| h10s2_xA | 4.909 / 0.288 / 3.04 | 1.172 / 0.206 / 1.02 | 5.364 / 0.267 / 4.57 | 4.396 / 0.361 / 4.20 |
| h10s2_xB | 4.946 / 0.315 / 2.78 | 1.143 / 0.238 / 1.12 | 5.298 / 0.278 / 4.67 | 4.437 / 0.334 / 3.93 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| cz2_xA | 4.061 | 12.147 | 5.099 | 1.597 | 21/24 | 5 | 23 | 5 |
| cz2_xB | 4.022 | 12.124 | 5.046 | 1.578 | 21/24 | 6 | 22 | 5 |
| h8s2_xA | 4.139 | 12.405 | 5.151 | 1.694 | 20/24 | 5 | 32 | 2 |
| h8s2_xB | 4.092 | 12.354 | 5.125 | 1.617 | 21/24 | 4 | 31 | 2 |
| h10s2_xA | 4.076 | 12.370 | 5.175 | 1.496 | 20/24 | 5 | 32 | 3 |
| h10s2_xB | 4.095 | 12.360 | 5.148 | 1.590 | 21/24 | 3 | 32 | 1 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | cz2_xA | cz2_xB | h8s2_xA | h8s2_xB | h10s2_xA | h10s2_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 5.381 | 3.272 | 4.455 | 33.568 | 11.963 | 4.375 | 3.130 | 7.192 | 7.987 | 3.190 | 3.139 | 3.502 | 3.526 | 3.687 | 3.507 |
| stall events | 1.089 | 0.521 | 0.817 | 5.877 | 2.240 | 0.817 | 0.513 | 1.321 | 1.560 | 0.537 | 0.528 | 0.611 | 0.598 | 0.619 | 0.601 |
| sessions with a stall | 0.357 | 0.224 | 0.264 | 0.652 | 0.363 | 0.275 | 0.245 | 0.315 | 0.363 | 0.274 | 0.276 | 0.320 | 0.307 | 0.323 | 0.313 |
| longest stall s | 6.868 | 3.041 | 6.539 | 9.931 | 5.550 | 3.354 | 3.518 | 4.447 | 4.791 | 3.024 | 3.033 | 3.255 | 3.241 | 3.316 | 3.231 |
| startup s | 5.270 | 1.486 | 5.270 | 1.486 | 2.442 | 1.486 | 2.081 | 1.486 | 1.486 | 1.486 | 1.486 | 1.486 | 1.486 | 1.486 | 1.486 |
| switches | 6.813 | 11.174 | 9.985 | 23.197 | 2.281 | 5.868 | 7.018 | 8.430 | 8.697 | 9.553 | 9.273 | 11.900 | 11.510 | 12.218 | 11.846 |
| smoothness penalty | 0.367 | 0.845 | 0.813 | 1.655 | 0.137 | 0.164 | 0.349 | 0.375 | 0.390 | 0.527 | 0.512 | 0.703 | 0.670 | 0.727 | 0.689 |
| oscillations | 1.504 | 4.584 | 4.378 | 17.327 | 0.118 | 0.208 | 1.077 | 3.109 | 3.363 | 3.383 | 3.101 | 5.010 | 4.618 | 5.250 | 4.857 |
| bitrate Mb/s | 6.274 | 5.489 | 5.932 | 6.857 | 5.017 | 2.542 | 5.111 | 5.601 | 5.862 | 6.115 | 6.045 | 6.470 | 6.399 | 6.492 | 6.414 |
| P.1203 O46 MOS | 2.927 | 2.847 | 2.915 | 2.730 | 2.677 | 2.378 | 2.778 | 2.515 | 2.493 | 2.890 | 2.885 | 2.922 | 2.924 | 2.919 | 2.926 |
| QoE mu 50 | -4.961 | -0.211 | -4.804 | -30.568 | -9.819 | -3.603 | -0.557 | -3.628 | -4.194 | 0.817 | 0.813 | 0.678 | 0.615 | 0.486 | 0.631 |
| log QoE | 2.039 | 2.039 | 1.978 | -0.105 | 1.521 | 1.493 | 1.981 | 1.586 | 1.645 | 2.109 | 2.106 | 2.119 | 2.120 | 2.105 | 2.116 |
| QoE, switch weight 2 | 2.061 | 2.245 | 1.130 | -7.900 | 0.039 | 0.300 | 2.710 | 2.018 | 1.989 | 3.534 | 3.510 | 3.436 | 3.422 | 3.349 | 3.407 |
| QoE, switch weight 4 | 1.327 | 0.554 | -0.495 | -11.210 | -0.234 | -0.027 | 2.012 | 1.269 | 1.208 | 2.480 | 2.485 | 2.030 | 2.082 | 1.895 | 2.029 |

### all / cz2_xA: failed checks

* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.077
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.084
* scenario norway_3g:train: -0.936 vs best competitor -0.912
* scenario norway_3g:metro: -5.240 vs best competitor -4.951
* scenario belgium_4g:train: 7.618 vs best competitor 8.916
* secondary, significantly worse: sessions with a stall vs bola: +0.050 (p 6e-05)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.030 (p 0.026)
* secondary, significantly worse: switches vs dashjs_throughput: +2.739 (p 1.8e-70)
* secondary, significantly worse: switches vs hlsjs: +7.272 (p 3.7e-130)
* secondary, significantly worse: switches vs festive: +3.685 (p 7.6e-62)
* secondary, significantly worse: switches vs robustmpc: +2.535 (p 4.1e-48)
* secondary, significantly worse: switches vs pensieve_v12: +1.123 (p 3.2e-14)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.856 (p 5.6e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.160 (p 4.2e-63)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.390 (p 4.1e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.363 (p 2.1e-121)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.178 (p 5.1e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.152 (p 1.2e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.137 (p 1.3e-36)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.879 (p 6.6e-66)
* secondary, significantly worse: oscillations vs hlsjs: +3.265 (p 4.1e-118)
* secondary, significantly worse: oscillations vs festive: +3.175 (p 1.6e-116)
* secondary, significantly worse: oscillations vs robustmpc: +2.306 (p 2.5e-87)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.274 (p 0.00028)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.159 (p 2.7e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.742 (p 2.7e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.037 (p 9.6e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.026 (p 0.00069)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.060 (p 0.1)
* secondary, worse mean (n.s.): stall events vs bola: +0.016 (p 0.41)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.024 (p 0.31)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.46)
* secondary, worse mean (n.s.): oscillations vs pensieve_ctrl13: +0.020 (p 0.13)

### all / cz2_xB: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.011
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.198
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.020
* scenario norway_3g:metro: -5.383 vs best competitor -4.951
* scenario belgium_4g:bicycle: 11.388 vs best competitor 11.506
* scenario belgium_4g:train: 7.213 vs best competitor 8.916
* secondary, significantly worse: sessions with a stall vs bola: +0.052 (p 1.6e-05)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.032 (p 0.021)
* secondary, significantly worse: switches vs dashjs_throughput: +2.460 (p 1.5e-62)
* secondary, significantly worse: switches vs hlsjs: +6.992 (p 1.8e-130)
* secondary, significantly worse: switches vs festive: +3.405 (p 1.5e-57)
* secondary, significantly worse: switches vs robustmpc: +2.255 (p 1.6e-41)
* secondary, significantly worse: switches vs pensieve_v12: +0.843 (p 3e-09)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.576 (p 2.6e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 3.5e-58)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.376 (p 2.4e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.349 (p 4.8e-121)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.163 (p 6.7e-60)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.138 (p 3.6e-49)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.122 (p 1.6e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.597 (p 1.8e-55)
* secondary, significantly worse: oscillations vs hlsjs: +2.983 (p 9.3e-115)
* secondary, significantly worse: oscillations vs festive: +2.893 (p 4.2e-114)
* secondary, significantly worse: oscillations vs robustmpc: +2.024 (p 9.5e-78)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.229 (p 3.3e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.812 (p 7e-52)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.042 (p 4.4e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.030 (p 3.1e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.009 (p 0.16)
* secondary, worse mean (n.s.): stall events vs bola: +0.007 (p 0.57)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.015 (p 0.49)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.013 (p 0.35)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.001 (p 0.97)

### all / h8s2_xA: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.400
* scenario norway_3g:train: -1.055 vs best competitor -0.912
* scenario norway_3g:metro: -5.327 vs best competitor -4.951
* scenario belgium_4g:train: 7.364 vs best competitor 8.916
* scenario ireland_4g:bus_A: 2.564 vs best competitor 2.825
* secondary, significantly worse: rebuffer s vs bola: +0.230 (p 1e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.372 (p 1.8e-05)
* secondary, significantly worse: stall events vs bola: +0.090 (p 2.2e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.098 (p 8.1e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.096 (p 8.2e-13)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.056 (p 5.1e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.044 (p 0.0028)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.075 (p 1.7e-07)
* secondary, significantly worse: longest stall s vs bola: +0.215 (p 6.7e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +5.086 (p 2.1e-115)
* secondary, significantly worse: switches vs bola: +0.726 (p 8.6e-05)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.915 (p 5.5e-17)
* secondary, significantly worse: switches vs hlsjs: +9.619 (p 8.6e-133)
* secondary, significantly worse: switches vs festive: +6.032 (p 9.1e-95)
* secondary, significantly worse: switches vs robustmpc: +4.882 (p 4.3e-93)
* secondary, significantly worse: switches vs pensieve_v12: +3.470 (p 1.7e-70)
* secondary, significantly worse: switches vs pensieve_ctrl13: +3.203 (p 4.5e-56)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.335 (p 5.8e-116)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.566 (p 1.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.539 (p 2.3e-127)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.353 (p 1.3e-106)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.328 (p 1.5e-100)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.313 (p 3.8e-83)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.506 (p 2.9e-106)
* secondary, significantly worse: oscillations vs bola: +0.427 (p 0.0014)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.633 (p 3.3e-05)
* secondary, significantly worse: oscillations vs hlsjs: +4.892 (p 2e-124)
* secondary, significantly worse: oscillations vs festive: +4.802 (p 1.1e-124)
* secondary, significantly worse: oscillations vs robustmpc: +3.933 (p 9e-116)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.901 (p 4.5e-50)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.647 (p 2e-38)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.386 (p 4.1e-22)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.005 (p 0.82)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.79)

### all / h8s2_xB: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:train: -0.965 vs best competitor -0.912
* scenario norway_3g:metro: -5.428 vs best competitor -4.951
* scenario belgium_4g:train: 7.478 vs best competitor 8.916
* secondary, significantly worse: rebuffer s vs bola: +0.254 (p 3.2e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.396 (p 6.3e-06)
* secondary, significantly worse: stall events vs bola: +0.077 (p 0.00011)
* secondary, significantly worse: stall events vs robustmpc: +0.085 (p 6.8e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.083 (p 2.4e-10)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.043 (p 0.0014)
* secondary, significantly worse: sessions with a stall vs festive: +0.032 (p 0.028)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.063 (p 1.3e-05)
* secondary, significantly worse: longest stall s vs bola: +0.200 (p 1.8e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +4.696 (p 5.1e-112)
* secondary, significantly worse: switches vs bola: +0.336 (p 0.018)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.524 (p 2.3e-12)
* secondary, significantly worse: switches vs hlsjs: +9.229 (p 8.4e-132)
* secondary, significantly worse: switches vs festive: +5.642 (p 1.7e-91)
* secondary, significantly worse: switches vs robustmpc: +4.491 (p 5.4e-89)
* secondary, significantly worse: switches vs pensieve_v12: +3.080 (p 4.1e-59)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.812 (p 2.3e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.303 (p 7.6e-115)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.533 (p 4.5e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.506 (p 5.6e-128)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.321 (p 4.7e-105)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.296 (p 1.6e-95)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.280 (p 1.8e-78)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.114 (p 5e-100)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.240 (p 0.021)
* secondary, significantly worse: oscillations vs hlsjs: +4.499 (p 4.9e-123)
* secondary, significantly worse: oscillations vs festive: +4.410 (p 4.9e-123)
* secondary, significantly worse: oscillations vs robustmpc: +3.540 (p 6.6e-111)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.509 (p 1.4e-35)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.255 (p 1.4e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.457 (p 3.4e-29)
* secondary, worse mean (n.s.): oscillations vs bola: +0.034 (p 0.3)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.7)

### all / h10s2_xA: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.400
* scenario norway_3g:train: -1.096 vs best competitor -0.912
* scenario norway_3g:metro: -5.552 vs best competitor -4.951
* scenario belgium_4g:train: 7.418 vs best competitor 8.916
* scenario ireland_4g:bus_A: 2.560 vs best competitor 2.825
* secondary, significantly worse: rebuffer s vs bola: +0.415 (p 3.2e-07)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.557 (p 2.9e-06)
* secondary, significantly worse: stall events vs bola: +0.098 (p 1.8e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.106 (p 1.7e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.099 (p 1.5e-13)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.059 (p 1.3e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.048 (p 0.0012)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.078 (p 4.8e-08)
* secondary, significantly worse: longest stall s vs bola: +0.275 (p 2.1e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +5.405 (p 2.6e-117)
* secondary, significantly worse: switches vs bola: +1.044 (p 6.3e-07)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.233 (p 2.2e-20)
* secondary, significantly worse: switches vs hlsjs: +9.937 (p 5.3e-133)
* secondary, significantly worse: switches vs festive: +6.350 (p 6.3e-98)
* secondary, significantly worse: switches vs robustmpc: +5.200 (p 2.7e-96)
* secondary, significantly worse: switches vs pensieve_v12: +3.788 (p 6.7e-75)
* secondary, significantly worse: switches vs pensieve_ctrl13: +3.521 (p 1.3e-61)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.360 (p 3.1e-117)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.590 (p 1.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.563 (p 1.2e-127)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.378 (p 8.8e-108)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.352 (p 4.5e-102)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.337 (p 8e-87)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.746 (p 6.8e-109)
* secondary, significantly worse: oscillations vs bola: +0.667 (p 2.1e-05)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.873 (p 2.5e-07)
* secondary, significantly worse: oscillations vs hlsjs: +5.132 (p 5.5e-125)
* secondary, significantly worse: oscillations vs festive: +5.042 (p 3.8e-125)
* secondary, significantly worse: oscillations vs robustmpc: +4.173 (p 3.6e-117)
* secondary, significantly worse: oscillations vs pensieve_v12: +2.141 (p 7.3e-54)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.887 (p 8.4e-45)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.365 (p 8.7e-21)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.008 (p 0.66)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.88)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.117 (p 0.57)

### all / h10s2_xB: failed checks

* scenario norway_3g:train: -0.966 vs best competitor -0.912
* scenario norway_3g:metro: -5.391 vs best competitor -4.951
* scenario belgium_4g:train: 7.473 vs best competitor 8.916
* secondary, significantly worse: rebuffer s vs bola: +0.235 (p 4.3e-06)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.376 (p 3.6e-06)
* secondary, significantly worse: stall events vs bola: +0.080 (p 2.5e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.088 (p 2e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.089 (p 2.2e-11)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.049 (p 0.00032)
* secondary, significantly worse: sessions with a stall vs festive: +0.038 (p 0.01)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.068 (p 2.7e-06)
* secondary, significantly worse: longest stall s vs bola: +0.190 (p 3.8e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +5.033 (p 3e-115)
* secondary, significantly worse: switches vs bola: +0.672 (p 0.00032)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.861 (p 5.2e-16)
* secondary, significantly worse: switches vs hlsjs: +9.565 (p 3.7e-132)
* secondary, significantly worse: switches vs festive: +5.978 (p 1.3e-95)
* secondary, significantly worse: switches vs robustmpc: +4.828 (p 1e-93)
* secondary, significantly worse: switches vs pensieve_v12: +3.416 (p 9.4e-65)
* secondary, significantly worse: switches vs pensieve_ctrl13: +3.149 (p 4.9e-54)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.321 (p 2.6e-118)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.552 (p 2.9e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.525 (p 2.8e-128)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.339 (p 1.4e-107)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.314 (p 2.1e-98)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.298 (p 2e-83)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.353 (p 5.8e-104)
* secondary, significantly worse: oscillations vs bola: +0.273 (p 0.024)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.479 (p 0.00078)
* secondary, significantly worse: oscillations vs hlsjs: +4.738 (p 2.6e-124)
* secondary, significantly worse: oscillations vs festive: +4.648 (p 2.6e-124)
* secondary, significantly worse: oscillations vs robustmpc: +3.779 (p 1.1e-113)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.747 (p 4.6e-42)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.494 (p 4.4e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.442 (p 1.1e-27)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.48)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| cz2_xA | 4.355 | 11.210 | 5.715 | 1.792 | 10/10 | 4 | 26 | 5 |
| cz2_xB | 4.335 | 11.186 | 5.667 | 1.811 | 10/10 | 4 | 25 | 4 |
| h8s2_xA | 4.477 | 11.546 | 5.810 | 1.928 | 9/10 | 2 | 31 | 5 |
| h8s2_xB | 4.420 | 11.475 | 5.766 | 1.855 | 10/10 | 0 | 29 | 5 |
| h10s2_xA | 4.396 | 11.501 | 5.844 | 1.689 | 9/10 | 2 | 33 | 3 |
| h10s2_xB | 4.437 | 11.484 | 5.810 | 1.837 | 10/10 | 0 | 30 | 4 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | cz2_xA | cz2_xB | h8s2_xA | h8s2_xB | h10s2_xA | h10s2_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.332 | 3.561 | 5.069 | 20.189 | 13.956 | 4.867 | 3.491 | 8.793 | 9.863 | 3.566 | 3.445 | 3.955 | 3.986 | 4.203 | 3.929 |
| stall events | 1.232 | 0.503 | 0.897 | 3.532 | 2.547 | 0.868 | 0.498 | 1.597 | 1.905 | 0.541 | 0.517 | 0.636 | 0.598 | 0.651 | 0.603 |
| sessions with a stall | 0.408 | 0.229 | 0.283 | 0.624 | 0.381 | 0.286 | 0.251 | 0.368 | 0.429 | 0.300 | 0.293 | 0.354 | 0.329 | 0.361 | 0.334 |
| longest stall s | 7.323 | 2.989 | 6.891 | 8.080 | 5.789 | 3.340 | 3.567 | 4.868 | 5.378 | 3.136 | 3.100 | 3.390 | 3.401 | 3.482 | 3.306 |
| startup s | 5.557 | 1.353 | 5.557 | 1.353 | 2.396 | 1.353 | 1.925 | 1.353 | 1.353 | 1.353 | 1.353 | 1.353 | 1.353 | 1.353 | 1.353 |
| switches | 7.400 | 12.281 | 10.936 | 20.019 | 2.319 | 6.185 | 7.551 | 8.703 | 8.285 | 9.947 | 9.702 | 12.731 | 12.419 | 13.068 | 12.756 |
| smoothness penalty | 0.439 | 0.952 | 0.923 | 1.619 | 0.152 | 0.181 | 0.415 | 0.419 | 0.408 | 0.622 | 0.604 | 0.852 | 0.810 | 0.881 | 0.832 |
| oscillations | 1.578 | 5.134 | 4.878 | 13.119 | 0.127 | 0.186 | 1.144 | 2.929 | 2.831 | 3.415 | 3.142 | 5.341 | 4.964 | 5.603 | 5.198 |
| bitrate Mb/s | 6.797 | 5.891 | 6.404 | 7.451 | 5.393 | 2.771 | 5.487 | 5.911 | 6.295 | 6.583 | 6.505 | 7.063 | 6.974 | 7.091 | 6.994 |
| P.1203 O46 MOS | 3.069 | 2.987 | 3.060 | 2.931 | 2.768 | 2.456 | 2.897 | 2.533 | 2.518 | 3.016 | 3.016 | 3.057 | 3.062 | 3.054 | 3.065 |
| QoE mu 50 | -5.773 | -0.076 | -5.361 | -16.150 | -11.444 | -3.757 | -0.455 | -4.861 | -5.558 | 0.941 | 1.005 | 0.794 | 0.715 | 0.541 | 0.772 |
| log QoE | 2.246 | 2.251 | 2.183 | 1.076 | 1.651 | 1.656 | 2.188 | 1.703 | 1.795 | 2.315 | 2.316 | 2.332 | 2.332 | 2.315 | 2.332 |
| QoE, switch weight 2 | 2.038 | 2.382 | 1.089 | -2.821 | -0.250 | 0.377 | 2.888 | 1.759 | 1.817 | 3.732 | 3.731 | 3.625 | 3.610 | 3.515 | 3.605 |
| QoE, switch weight 4 | 1.161 | 0.478 | -0.756 | -6.058 | -0.553 | 0.015 | 2.058 | 0.921 | 1.001 | 2.488 | 2.523 | 1.920 | 1.989 | 1.753 | 1.941 |

### irish4g / cz2_xA: failed checks

* mean easy vs bba0: tie (+0.479, p 0.12)
* per-session easy vs bba0: won 16/26, median +0.253, p 0.17
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.077
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.084
* secondary, significantly worse: rebuffer s vs bola: +0.004 (p 0.014)
* secondary, significantly worse: sessions with a stall vs bola: +0.071 (p 7e-06)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.049 (p 0.0026)
* secondary, significantly worse: longest stall s vs bola: +0.147 (p 0.00021)
* secondary, significantly worse: switches vs dashjs_throughput: +2.547 (p 2.8e-44)
* secondary, significantly worse: switches vs hlsjs: +7.629 (p 3e-90)
* secondary, significantly worse: switches vs festive: +3.763 (p 9.5e-45)
* secondary, significantly worse: switches vs robustmpc: +2.397 (p 7.2e-30)
* secondary, significantly worse: switches vs pensieve_v12: +1.244 (p 9.8e-12)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.663 (p 1.3e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.183 (p 6.5e-43)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.470 (p 2.2e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.441 (p 2.5e-85)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.207 (p 5.9e-50)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.203 (p 9.8e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.214 (p 7.3e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.837 (p 2.1e-43)
* secondary, significantly worse: oscillations vs hlsjs: +3.288 (p 1e-81)
* secondary, significantly worse: oscillations vs festive: +3.229 (p 5.5e-80)
* secondary, significantly worse: oscillations vs robustmpc: +2.271 (p 9.8e-60)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.486 (p 2.6e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.585 (p 3.3e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.215 (p 2.9e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.868 (p 2.6e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.053 (p 6.6e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.044 (p 5.9e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.075 (p 0.055)
* secondary, worse mean (n.s.): stall events vs bola: +0.037 (p 0.099)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.017 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.014 (p 0.47)

### irish4g / cz2_xB: failed checks

* mean easy vs bba0: tie (+0.455, p 0.14)
* per-session easy vs bba0: won 15/26, median +0.324, p 0.26
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.198
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.020
* secondary, significantly worse: sessions with a stall vs bola: +0.064 (p 1.6e-05)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.042 (p 0.0097)
* secondary, significantly worse: longest stall s vs bola: +0.111 (p 0.00045)
* secondary, significantly worse: switches vs dashjs_throughput: +2.302 (p 3e-39)
* secondary, significantly worse: switches vs hlsjs: +7.383 (p 1.5e-90)
* secondary, significantly worse: switches vs festive: +3.517 (p 2.4e-42)
* secondary, significantly worse: switches vs robustmpc: +2.151 (p 1.1e-25)
* secondary, significantly worse: switches vs pensieve_v12: +0.998 (p 1.1e-08)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.417 (p 8.7e-15)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.165 (p 1.3e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.452 (p 1.7e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.422 (p 2.7e-85)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.189 (p 3e-45)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.184 (p 9.3e-42)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.196 (p 1.6e-42)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.564 (p 5.5e-36)
* secondary, significantly worse: oscillations vs hlsjs: +3.015 (p 1.7e-79)
* secondary, significantly worse: oscillations vs festive: +2.956 (p 3.1e-79)
* secondary, significantly worse: oscillations vs robustmpc: +1.998 (p 4.2e-53)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.214 (p 0.0087)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.312 (p 0.0031)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.292 (p 2e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.946 (p 5.3e-37)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.053 (p 3.8e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.044 (p 2.2e-06)
* secondary, worse mean (n.s.): stall events vs bola: +0.014 (p 0.44)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.019 (p 0.49)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.52)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.71)

### irish4g / h8s2_xA: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.400
* scenario ireland_4g:bus_A: 2.564 vs best competitor 2.825
* secondary, significantly worse: rebuffer s vs bola: +0.394 (p 4.3e-07)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.464 (p 1.2e-05)
* secondary, significantly worse: stall events vs bola: +0.132 (p 1.4e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.137 (p 3.5e-07)
* secondary, significantly worse: sessions with a stall vs bola: +0.125 (p 2e-13)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.071 (p 4e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.068 (p 0.00028)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.103 (p 9.4e-09)
* secondary, significantly worse: longest stall s vs bola: +0.401 (p 5.8e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +5.331 (p 8.1e-82)
* secondary, significantly worse: switches vs bola: +0.449 (p 0.027)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.795 (p 1.5e-10)
* secondary, significantly worse: switches vs hlsjs: +10.412 (p 1.4e-91)
* secondary, significantly worse: switches vs festive: +6.546 (p 9.3e-70)
* secondary, significantly worse: switches vs robustmpc: +5.180 (p 2.5e-66)
* secondary, significantly worse: switches vs pensieve_v12: +4.027 (p 1.6e-57)
* secondary, significantly worse: switches vs pensieve_ctrl13: +4.446 (p 2.5e-66)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.414 (p 1.4e-84)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.701 (p 9.4e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.671 (p 1e-88)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.437 (p 5.7e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.433 (p 2.9e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.445 (p 3.8e-82)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.763 (p 1.9e-75)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.463 (p 0.012)
* secondary, significantly worse: oscillations vs hlsjs: +5.214 (p 1.4e-86)
* secondary, significantly worse: oscillations vs festive: +5.154 (p 1.4e-86)
* secondary, significantly worse: oscillations vs robustmpc: +4.197 (p 1.9e-81)
* secondary, significantly worse: oscillations vs pensieve_v12: +2.412 (p 7.8e-48)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +2.510 (p 5.7e-53)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.388 (p 3.8e-12)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.050 (p 0.78)
* secondary, worse mean (n.s.): oscillations vs bola: +0.207 (p 0.15)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.86)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.003 (p 0.083)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.138 (p 0.2)

### irish4g / h8s2_xB: failed checks

* none
* secondary, significantly worse: rebuffer s vs bola: +0.425 (p 2.2e-06)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.495 (p 1.8e-05)
* secondary, significantly worse: stall events vs bola: +0.095 (p 7.8e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.100 (p 0.00012)
* secondary, significantly worse: sessions with a stall vs bola: +0.100 (p 5.5e-10)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.046 (p 0.0055)
* secondary, significantly worse: sessions with a stall vs festive: +0.042 (p 0.018)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.078 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs bola: +0.412 (p 1.2e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +5.019 (p 2.6e-80)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.483 (p 4.7e-08)
* secondary, significantly worse: switches vs hlsjs: +10.100 (p 3.2e-90)
* secondary, significantly worse: switches vs festive: +6.234 (p 1.3e-68)
* secondary, significantly worse: switches vs robustmpc: +4.868 (p 2.1e-64)
* secondary, significantly worse: switches vs pensieve_v12: +3.715 (p 2.4e-51)
* secondary, significantly worse: switches vs pensieve_ctrl13: +4.134 (p 4.5e-62)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.372 (p 3e-83)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.659 (p 1.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.629 (p 9.4e-89)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.395 (p 3.3e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.391 (p 1.3e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.403 (p 9.6e-80)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.386 (p 7.9e-72)
* secondary, significantly worse: oscillations vs hlsjs: +4.837 (p 1.2e-85)
* secondary, significantly worse: oscillations vs festive: +4.778 (p 6.3e-86)
* secondary, significantly worse: oscillations vs robustmpc: +3.820 (p 6.3e-79)
* secondary, significantly worse: oscillations vs pensieve_v12: +2.036 (p 3.5e-39)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +2.134 (p 1.4e-45)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.477 (p 2.6e-17)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.061 (p 0.89)
* secondary, worse mean (n.s.): switches vs bola: +0.137 (p 0.24)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.086 (p 0.29)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.88)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.069 (p 0.63)

### irish4g / h10s2_xA: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.400
* scenario ireland_4g:bus_A: 2.560 vs best competitor 2.825
* secondary, significantly worse: rebuffer s vs bola: +0.642 (p 3.6e-08)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.712 (p 4.9e-06)
* secondary, significantly worse: stall events vs bola: +0.147 (p 3.2e-09)
* secondary, significantly worse: stall events vs robustmpc: +0.153 (p 3e-08)
* secondary, significantly worse: sessions with a stall vs bola: +0.132 (p 1.7e-14)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.078 (p 5.2e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.075 (p 6.3e-05)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.110 (p 1.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.493 (p 3e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +5.668 (p 8.2e-83)
* secondary, significantly worse: switches vs bola: +0.786 (p 0.0011)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.132 (p 4.3e-13)
* secondary, significantly worse: switches vs hlsjs: +10.749 (p 2.3e-91)
* secondary, significantly worse: switches vs festive: +6.883 (p 8.5e-72)
* secondary, significantly worse: switches vs robustmpc: +5.517 (p 1.5e-68)
* secondary, significantly worse: switches vs pensieve_v12: +4.364 (p 4.8e-60)
* secondary, significantly worse: switches vs pensieve_ctrl13: +4.783 (p 6.9e-70)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.442 (p 2.4e-85)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.729 (p 1.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.700 (p 9.2e-89)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.466 (p 1.7e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.462 (p 5.3e-83)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.473 (p 1.1e-83)
* secondary, significantly worse: oscillations vs dashjs_throughput: +4.025 (p 2.8e-77)
* secondary, significantly worse: oscillations vs bola: +0.469 (p 0.014)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.725 (p 0.00052)
* secondary, significantly worse: oscillations vs hlsjs: +5.476 (p 5.9e-87)
* secondary, significantly worse: oscillations vs festive: +5.417 (p 9.2e-87)
* secondary, significantly worse: oscillations vs robustmpc: +4.459 (p 7.1e-83)
* secondary, significantly worse: oscillations vs pensieve_v12: +2.675 (p 4.4e-50)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +2.773 (p 2.8e-58)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.360 (p 4.4e-11)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.305 (p 0.025)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.142 (p 0.55)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.79)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.006 (p 0.13)

### irish4g / h10s2_xB: failed checks

* none
* secondary, significantly worse: rebuffer s vs bola: +0.368 (p 7e-07)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.438 (p 2.6e-05)
* secondary, significantly worse: stall events vs bola: +0.100 (p 2.2e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.105 (p 3.5e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.105 (p 1.4e-10)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.051 (p 0.0021)
* secondary, significantly worse: sessions with a stall vs festive: +0.047 (p 0.0082)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.083 (p 4.2e-06)
* secondary, significantly worse: longest stall s vs bola: +0.317 (p 1.1e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +5.356 (p 3.9e-82)
* secondary, significantly worse: switches vs bola: +0.475 (p 0.026)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.820 (p 1.8e-10)
* secondary, significantly worse: switches vs hlsjs: +10.437 (p 3.4e-90)
* secondary, significantly worse: switches vs festive: +6.571 (p 2.9e-71)
* secondary, significantly worse: switches vs robustmpc: +5.205 (p 8e-68)
* secondary, significantly worse: switches vs pensieve_v12: +4.053 (p 3.2e-54)
* secondary, significantly worse: switches vs pensieve_ctrl13: +4.471 (p 6.4e-66)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.394 (p 2e-85)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.681 (p 6.7e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.651 (p 6.8e-89)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.417 (p 6.6e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.413 (p 3e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.424 (p 3.9e-82)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.620 (p 2.6e-74)
* secondary, significantly worse: oscillations vs hlsjs: +5.071 (p 6.5e-87)
* secondary, significantly worse: oscillations vs festive: +5.012 (p 3.2e-87)
* secondary, significantly worse: oscillations vs robustmpc: +4.054 (p 6.6e-81)
* secondary, significantly worse: oscillations vs pensieve_v12: +2.269 (p 3.6e-43)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +2.368 (p 3.6e-50)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.457 (p 3.5e-16)
* secondary, worse mean (n.s.): oscillations vs bola: +0.064 (p 0.52)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.320 (p 0.058)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.63)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.117 (p 0.21)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| cz2_xA | 3.462 | 14.361 | 4.019 | 1.097 | 11/14 | 4 | 16 | 5 |
| cz2_xB | 3.384 | 14.342 | 3.955 | 0.982 | 11/14 | 6 | 14 | 12 |
| h8s2_xA | 3.447 | 14.434 | 3.993 | 1.095 | 11/14 | 4 | 22 | 8 |
| h8s2_xB | 3.424 | 14.430 | 3.999 | 1.009 | 11/14 | 4 | 23 | 9 |
| h10s2_xA | 3.421 | 14.423 | 3.999 | 1.002 | 11/14 | 3 | 22 | 8 |
| h10s2_xB | 3.397 | 14.430 | 3.985 | 0.957 | 11/14 | 3 | 23 | 9 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | cz2_xA | cz2_xB | h8s2_xA | h8s2_xB | h10s2_xA | h10s2_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 3.438 | 2.682 | 3.201 | 60.880 | 7.894 | 3.372 | 2.394 | 3.923 | 4.157 | 2.422 | 2.514 | 2.576 | 2.586 | 2.633 | 2.645 |
| stall events | 0.796 | 0.557 | 0.654 | 10.664 | 1.612 | 0.713 | 0.543 | 0.758 | 0.855 | 0.529 | 0.550 | 0.561 | 0.599 | 0.554 | 0.595 |
| sessions with a stall | 0.253 | 0.215 | 0.225 | 0.709 | 0.325 | 0.253 | 0.232 | 0.208 | 0.228 | 0.221 | 0.242 | 0.249 | 0.263 | 0.246 | 0.270 |
| longest stall s | 5.937 | 3.146 | 5.819 | 13.709 | 5.062 | 3.384 | 3.417 | 3.589 | 3.593 | 2.795 | 2.897 | 2.980 | 2.914 | 2.978 | 3.078 |
| startup s | 4.684 | 1.757 | 4.684 | 1.757 | 2.536 | 1.757 | 2.400 | 1.757 | 1.757 | 1.757 | 1.757 | 1.757 | 1.757 | 1.757 | 1.757 |
| switches | 5.616 | 8.913 | 8.045 | 29.685 | 2.204 | 5.221 | 5.931 | 7.872 | 9.540 | 8.747 | 8.398 | 10.204 | 9.654 | 10.484 | 9.990 |
| smoothness penalty | 0.222 | 0.627 | 0.589 | 1.730 | 0.107 | 0.128 | 0.215 | 0.284 | 0.354 | 0.333 | 0.326 | 0.397 | 0.384 | 0.413 | 0.396 |
| oscillations | 1.353 | 3.460 | 3.356 | 25.917 | 0.100 | 0.253 | 0.941 | 3.478 | 4.450 | 3.318 | 3.017 | 4.336 | 3.910 | 4.529 | 4.159 |
| bitrate Mb/s | 5.205 | 4.669 | 4.968 | 5.643 | 4.248 | 2.073 | 4.342 | 4.969 | 4.979 | 5.160 | 5.104 | 5.260 | 5.226 | 5.267 | 5.230 |
| P.1203 O46 MOS | 2.637 | 2.559 | 2.621 | 2.319 | 2.491 | 2.220 | 2.534 | 2.479 | 2.444 | 2.633 | 2.618 | 2.648 | 2.641 | 2.644 | 2.641 |
| QoE mu 50 | -3.304 | -0.487 | -3.667 | -60.002 | -6.501 | -3.289 | -0.765 | -1.111 | -1.409 | 0.562 | 0.421 | 0.441 | 0.410 | 0.375 | 0.343 |
| log QoE | 1.617 | 1.606 | 1.560 | -2.517 | 1.256 | 1.161 | 1.558 | 1.346 | 1.340 | 1.687 | 1.679 | 1.683 | 1.686 | 1.678 | 1.677 |
| QoE, switch weight 2 | 2.109 | 1.965 | 1.215 | -18.269 | 0.629 | 0.143 | 2.347 | 2.547 | 2.339 | 3.129 | 3.058 | 3.050 | 3.039 | 3.009 | 3.002 |
| QoE, switch weight 4 | 1.665 | 0.711 | 0.037 | -21.729 | 0.416 | -0.113 | 1.917 | 1.980 | 1.630 | 2.463 | 2.406 | 2.255 | 2.271 | 2.184 | 2.210 |

### v3pool / cz2_xA: failed checks

* per-session easy vs dashjs_throughput: won 8/11, median +0.785, p 0.054
* scenario norway_3g:train: -0.936 vs best competitor -0.912
* scenario norway_3g:metro: -5.240 vs best competitor -4.951
* scenario belgium_4g:train: 7.618 vs best competitor 8.916
* secondary, significantly worse: switches vs dashjs_throughput: +3.131 (p 1.3e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.702 (p 0.017)
* secondary, significantly worse: switches vs hlsjs: +6.543 (p 3.4e-40)
* secondary, significantly worse: switches vs festive: +3.526 (p 7.4e-19)
* secondary, significantly worse: switches vs robustmpc: +2.817 (p 1.2e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.875 (p 0.00073)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.111 (p 5.5e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.226 (p 5.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.205 (p 5.1e-39)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.118 (p 7.7e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.049 (p 2.2e-11)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.965 (p 1.2e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.218 (p 1.4e-37)
* secondary, significantly worse: oscillations vs festive: +3.066 (p 1.1e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.377 (p 6.9e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.483 (p 2.9e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.029 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.79)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.61)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.046 (p 0.74)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.99)

### v3pool / cz2_xB: failed checks

* per-session easy vs dashjs_throughput: won 8/11, median +0.785, p 0.054
* mean easy vs pensieve_ctrl13: tie (+0.316, p 0.073)
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.011
* scenario norway_3g:metro: -5.383 vs best competitor -4.951
* scenario belgium_4g:bicycle: 11.388 vs best competitor 11.506
* scenario belgium_4g:train: 7.213 vs best competitor 8.916
* secondary, significantly worse: switches vs dashjs_throughput: +2.782 (p 1.1e-24)
* secondary, significantly worse: switches vs hlsjs: +6.194 (p 8.3e-40)
* secondary, significantly worse: switches vs festive: +3.176 (p 3.1e-17)
* secondary, significantly worse: switches vs robustmpc: +2.467 (p 3.1e-17)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.104 (p 9.8e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.219 (p 6.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.198 (p 7.1e-39)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.111 (p 2.1e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.042 (p 2.3e-11)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.664 (p 1.3e-20)
* secondary, significantly worse: oscillations vs hlsjs: +2.917 (p 2e-36)
* secondary, significantly worse: oscillations vs festive: +2.765 (p 4.7e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.076 (p 5.9e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.539 (p 4.8e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.120 (p 0.69)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.88)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.028 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.017 (p 0.54)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.73)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.035 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.014 (p 0.64)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.353 (p 0.1)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.526 (p 0.05)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.101 (p 0.71)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.36)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.003 (p 0.9)

### v3pool / h8s2_xA: failed checks

* per-session easy vs dashjs_throughput: won 8/11, median +0.785, p 0.054
* scenario norway_3g:train: -1.055 vs best competitor -0.912
* scenario norway_3g:metro: -5.327 vs best competitor -4.951
* scenario belgium_4g:train: 7.364 vs best competitor 8.916
* secondary, significantly worse: switches vs dashjs_throughput: +4.588 (p 1.1e-34)
* secondary, significantly worse: switches vs bola: +1.291 (p 0.00037)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.159 (p 7.8e-08)
* secondary, significantly worse: switches vs hlsjs: +8.000 (p 3.9e-41)
* secondary, significantly worse: switches vs festive: +4.983 (p 5e-26)
* secondary, significantly worse: switches vs robustmpc: +4.273 (p 5.7e-28)
* secondary, significantly worse: switches vs pensieve_v12: +2.332 (p 1.7e-14)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.664 (p 0.027)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.175 (p 1.1e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.291 (p 3.7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.270 (p 5.6e-40)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.183 (p 5.6e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.114 (p 6.1e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.043 (p 7.6e-05)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.983 (p 7.1e-32)
* secondary, significantly worse: oscillations vs bola: +0.875 (p 0.00066)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.979 (p 0.00031)
* secondary, significantly worse: oscillations vs hlsjs: +4.235 (p 4.3e-39)
* secondary, significantly worse: oscillations vs festive: +4.083 (p 2.1e-39)
* secondary, significantly worse: oscillations vs robustmpc: +3.394 (p 3.8e-35)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.858 (p 1.9e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.383 (p 6.2e-14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.182 (p 0.37)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 1)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.017 (p 0.77)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.035 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.51)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.091)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.021 (p 0.4)

### v3pool / h8s2_xB: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:train: -0.965 vs best competitor -0.912
* scenario norway_3g:metro: -5.428 vs best competitor -4.951
* scenario belgium_4g:train: 7.478 vs best competitor 8.916
* secondary, significantly worse: sessions with a stall vs bola: +0.048 (p 0.042)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.055 (p 0.033)
* secondary, significantly worse: switches vs dashjs_throughput: +4.038 (p 1.2e-32)
* secondary, significantly worse: switches vs bola: +0.740 (p 0.02)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.609 (p 1.3e-05)
* secondary, significantly worse: switches vs hlsjs: +7.450 (p 5.9e-41)
* secondary, significantly worse: switches vs festive: +4.433 (p 6.4e-24)
* secondary, significantly worse: switches vs robustmpc: +3.723 (p 1.3e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.782 (p 8e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.162 (p 5.1e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.278 (p 2.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.256 (p 1.3e-40)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.169 (p 8.1e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.101 (p 7.5e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.030 (p 0.0012)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.557 (p 2.9e-29)
* secondary, significantly worse: oscillations vs bola: +0.450 (p 0.027)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.554 (p 0.014)
* secondary, significantly worse: oscillations vs hlsjs: +3.810 (p 1.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.657 (p 2.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.969 (p 5.6e-33)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.433 (p 0.046)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.417 (p 1.1e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.193 (p 0.12)
* secondary, worse mean (n.s.): stall events vs bola: +0.042 (p 0.25)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.055 (p 0.17)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.010 (p 0.71)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.038 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.010 (p 0.71)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.031 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.035 (p 0.18)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.114 (p 0.44)

### v3pool / h10s2_xA: failed checks

* scenario norway_3g:train: -1.096 vs best competitor -0.912
* scenario norway_3g:metro: -5.552 vs best competitor -4.951
* scenario belgium_4g:train: 7.418 vs best competitor 8.916
* secondary, significantly worse: switches vs dashjs_throughput: +4.869 (p 1.7e-35)
* secondary, significantly worse: switches vs bola: +1.571 (p 9e-05)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.439 (p 1.3e-08)
* secondary, significantly worse: switches vs hlsjs: +8.280 (p 2.7e-41)
* secondary, significantly worse: switches vs festive: +5.263 (p 6.2e-27)
* secondary, significantly worse: switches vs robustmpc: +4.554 (p 8.4e-29)
* secondary, significantly worse: switches vs pensieve_v12: +2.612 (p 3.2e-16)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.945 (p 0.0041)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.190 (p 2.2e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.306 (p 3.7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.285 (p 3.7e-40)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.198 (p 1.6e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.129 (p 4.8e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.058 (p 8.7e-06)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.176 (p 9.8e-33)
* secondary, significantly worse: oscillations vs bola: +1.069 (p 0.00013)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.173 (p 5.8e-05)
* secondary, significantly worse: oscillations vs hlsjs: +4.429 (p 3.2e-39)
* secondary, significantly worse: oscillations vs festive: +4.277 (p 1.3e-39)
* secondary, significantly worse: oscillations vs robustmpc: +3.588 (p 4.5e-35)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.052 (p 1.7e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.375 (p 1.2e-13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.239 (p 0.23)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.010 (p 0.9)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.031 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.021 (p 0.4)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.61)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.038 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.5)
* secondary, worse mean (n.s.): oscillations vs pensieve_ctrl13: +0.080 (p 0.44)

### v3pool / h10s2_xB: failed checks

* scenario norway_3g:train: -0.966 vs best competitor -0.912
* scenario norway_3g:metro: -5.391 vs best competitor -4.951
* scenario belgium_4g:train: 7.473 vs best competitor 8.916
* secondary, significantly worse: sessions with a stall vs bola: +0.055 (p 0.019)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.062 (p 0.015)
* secondary, significantly worse: switches vs dashjs_throughput: +4.374 (p 6.1e-34)
* secondary, significantly worse: switches vs bola: +1.076 (p 0.0026)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.945 (p 8e-07)
* secondary, significantly worse: switches vs hlsjs: +7.785 (p 4.4e-41)
* secondary, significantly worse: switches vs festive: +4.768 (p 3.1e-25)
* secondary, significantly worse: switches vs robustmpc: +4.059 (p 5.9e-27)
* secondary, significantly worse: switches vs pensieve_v12: +2.118 (p 3.5e-12)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.174 (p 9.2e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.289 (p 2.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.268 (p 1.4e-40)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.181 (p 2.5e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.112 (p 1.2e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.041 (p 0.00011)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.806 (p 9.9e-31)
* secondary, significantly worse: oscillations vs bola: +0.699 (p 0.0033)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.803 (p 0.0016)
* secondary, significantly worse: oscillations vs hlsjs: +4.059 (p 1.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.907 (p 2.6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +3.218 (p 8e-34)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.682 (p 0.0016)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.412 (p 4.8e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.251 (p 0.062)
* secondary, worse mean (n.s.): stall events vs bola: +0.038 (p 0.21)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.052 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.017 (p 0.52)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.045 (p 0.075)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.017 (p 0.54)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.038 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.042 (p 0.11)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.450 (p 0.082)
