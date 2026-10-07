# v3 development run v3_d12

Sessions: 289 (easy 11, medium 184, hard 94), 14 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 13.541 | 2.562 | -0.635 | 1.940 |
| bola | 12.413 | 2.844 | 0.071 | 2.306 |
| dashjs_dynamic | 12.487 | 1.950 | -0.986 | 1.396 |
| bba0 | 13.570 | -16.149 | -13.398 | -14.123 |
| hlsjs | 12.875 | 1.455 | -2.912 | 0.469 |
| festive | 0.145 | -0.879 | -1.625 | -1.082 |
| robustmpc | 12.898 | 2.922 | -0.093 | 2.321 |
| D2_s3 | 14.513 | **3.859** | 1.088 | **3.363** |
| D1_s1 | **14.542** | 3.797 | 1.120 | 3.335 |
| D1_s2 | 14.536 | 3.776 | 1.072 | 3.306 |
| D2_s0 | 14.482 | 3.767 | 1.117 | 3.313 |
| D2_s1 | 14.531 | 3.797 | 1.133 | 3.339 |
| D2_s2 | 14.526 | 3.776 | 1.106 | 3.317 |
| D2_s4 | 14.483 | 3.766 | 1.089 | 3.303 |
| D3_s0 | 14.461 | 3.775 | 1.113 | 3.316 |
| D3_s1 | 14.508 | 3.785 | 1.138 | 3.332 |
| D3_s2 | 14.504 | 3.810 | 1.104 | 3.336 |
| D3_s3 | 14.502 | 3.824 | **1.147** | 3.360 |
| D3_s4 | 14.464 | 3.814 | 1.088 | 3.333 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=6) | belgium_4g:bus (easy, n=5) | belgium_4g:tram (medium, n=6) | ireland_5g:static (medium, n=41) | norway_3g:bus (medium, n=11) | norway_3g:train (hard, n=19) | ireland_5g:driving (hard, n=37) | norway_3g:ferry (hard, n=21) | norway_3g:metro (hard, n=14) | norway_3g:car (hard, n=3) | belgium_4g:bicycle (medium, n=4) | belgium_4g:foot (medium, n=9) | belgium_4g:train (medium, n=6) | norway_3g:tram (medium, n=107) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 13.386 | 13.728 | 10.777 | 11.180 | -1.529 | -3.001 | 5.134 | -4.054 | -7.366 | -1.441 | 10.464 | 11.909 | 7.293 | -2.127 |
| bola | 12.156 | 12.722 | 9.547 | 9.722 | 0.071 | -1.670 | 4.630 | -2.418 | -5.991 | 0.588 | 10.224 | 11.171 | 5.642 | -1.015 |
| dashjs_dynamic | 12.150 | 12.892 | 9.301 | 9.363 | -1.536 | -2.873 | 4.175 | -4.054 | -7.367 | -1.441 | 9.649 | 10.883 | 4.493 | -2.127 |
| bba0 | 13.240 | 13.966 | 10.857 | 10.774 | -11.291 | -25.385 | 5.205 | -21.737 | -34.421 | -10.438 | 11.309 | 12.498 | 7.680 | -33.252 |
| hlsjs | 12.701 | 13.084 | 7.254 | 9.827 | -2.308 | -4.075 | 0.954 | -5.837 | -7.731 | -0.277 | 8.370 | 9.971 | 5.555 | -2.896 |
| festive | 0.112 | 0.184 | 0.232 | -0.746 | 0.045 | -2.279 | 0.845 | -2.512 | -6.392 | 0.525 | 0.319 | 0.220 | 0.097 | -1.278 |
| robustmpc | 12.940 | 12.847 | 9.622 | 10.525 | -0.346 | -1.716 | 4.552 | -2.654 | -6.470 | 0.579 | 10.140 | 11.391 | 5.906 | -1.181 |
| D2_s3 | 14.594 | 14.417 | 11.989 | 12.423 | 0.559 | -1.495 | 6.784 | -1.880 | -5.910 | 0.619 | 11.681 | 12.878 | 8.763 | -0.866 |
| D1_s1 | 14.607 | 14.463 | 12.094 | 12.345 | 0.580 | -1.480 | 6.873 | -1.865 | -5.979 | 0.663 | 11.594 | 12.867 | 8.735 | -0.945 |
| D1_s2 | 14.594 | 14.468 | 12.093 | 12.154 | 0.567 | -1.568 | 6.758 | -1.884 | -5.849 | 0.660 | 11.727 | 12.871 | 8.742 | -0.911 |
| D2_s0 | 14.542 | 14.408 | 12.042 | 12.408 | 0.562 | -1.549 | 6.907 | -1.940 | -5.881 | 0.655 | 11.536 | 12.803 | 8.536 | -0.996 |
| D2_s1 | 14.587 | 14.463 | 12.239 | 12.326 | 0.577 | -1.492 | 6.934 | -1.893 | -5.991 | 0.636 | 11.548 | 12.853 | 8.660 | -0.938 |
| D2_s2 | 14.594 | 14.445 | 12.204 | 12.170 | 0.585 | -1.513 | 6.830 | -1.896 | -5.861 | 0.627 | 11.676 | 12.816 | 8.694 | -0.916 |
| D2_s4 | 14.587 | 14.359 | 12.237 | 12.273 | 0.103 | -1.608 | 6.814 | -1.859 | -5.856 | 0.622 | 11.671 | 12.807 | 8.640 | -0.922 |
| D3_s0 | 14.573 | 14.327 | 12.162 | 12.344 | 0.571 | -1.620 | 6.867 | -1.887 | -5.788 | 0.663 | 11.513 | 12.844 | 8.536 | -0.968 |
| D3_s1 | 14.587 | 14.414 | 12.226 | 12.314 | 0.558 | -1.431 | 6.885 | -1.881 | -5.932 | 0.644 | 11.541 | 12.853 | 8.640 | -0.950 |
| D3_s2 | 14.553 | 14.445 | 12.142 | 12.328 | 0.558 | -1.532 | 6.829 | -1.891 | -5.863 | 0.660 | 11.679 | 12.791 | 8.582 | -0.905 |
| D3_s3 | 14.573 | 14.417 | 12.003 | 12.371 | 0.562 | -1.447 | 6.861 | -1.877 | -5.790 | 0.633 | 11.615 | 12.850 | 8.731 | -0.900 |
| D3_s4 | 14.553 | 14.359 | 12.176 | 12.379 | 0.306 | -1.609 | 6.804 | -1.848 | -5.859 | 0.634 | 11.610 | 12.807 | 8.616 | -0.893 |

D2_s3: above the best competitor in 14/14 scenarios
D1_s1: above the best competitor in 14/14 scenarios
D1_s2: above the best competitor in 14/14 scenarios
D2_s0: above the best competitor in 14/14 scenarios
D2_s1: above the best competitor in 14/14 scenarios
D2_s2: above the best competitor in 14/14 scenarios
D2_s4: above the best competitor in 14/14 scenarios
D3_s0: above the best competitor in 14/14 scenarios
D3_s1: above the best competitor in 14/14 scenarios
D3_s2: above the best competitor in 14/14 scenarios
D3_s3: above the best competitor in 14/14 scenarios
D3_s4: above the best competitor in 14/14 scenarios

## D2_s3 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.423 | [+1.255, +1.596] | 257/289 | 1.3e-41 | 1.7e-40 | BETTER |
| pooled | bola | +1.056 | [+0.865, +1.255] | 212/289 | 5.5e-22 | 5.5e-24 | BETTER |
| pooled | dashjs_dynamic | +1.967 | [+1.760, +2.185] | 270/289 | 2.3e-49 | 5.9e-45 | BETTER |
| pooled | bba0 | +17.486 | [+15.559, +19.425] | 272/289 | 2e-48 | 5.9e-45 | BETTER |
| pooled | hlsjs | +2.894 | [+2.256, +3.643] | 240/289 | 1.1e-14 | 8e-33 | BETTER |
| pooled | festive | +4.445 | [+3.770, +5.128] | 236/289 | 1.1e-29 | 1.7e-33 | BETTER |
| pooled | robustmpc | +1.042 | [+0.873, +1.214] | 239/289 | 1.6e-26 | 2.8e-32 | BETTER |
| easy | dashjs_throughput | +0.972 | [+0.469, +1.493] | 9/11 | 0.0057 | 0.0098 | BETTER |
| easy | bola | +2.100 | [+1.336, +2.998] | 11/11 | 0.00097 | 0.0011 | BETTER |
| easy | dashjs_dynamic | +2.026 | [+1.219, +2.960] | 11/11 | 0.0017 | 0.0011 | BETTER |
| easy | bba0 | +0.943 | [+0.441, +1.575] | 11/11 | 0.011 | 0.0011 | BETTER |
| easy | hlsjs | +1.638 | [+0.442, +2.995] | 10/11 | 0.035 | 0.003 | BETTER |
| easy | festive | +14.368 | [+14.044, +14.627] | 11/11 | 1.2e-15 | 0.0011 | BETTER |
| easy | robustmpc | +1.615 | [+1.213, +2.002] | 11/11 | 2.2e-05 | 0.0011 | BETTER |
| medium | dashjs_throughput | +1.297 | [+1.080, +1.539] | 157/184 | 2.2e-21 | 5.5e-24 | BETTER |
| medium | bola | +1.015 | [+0.787, +1.268] | 129/184 | 1.3e-13 | 1.9e-14 | BETTER |
| medium | dashjs_dynamic | +1.909 | [+1.654, +2.197] | 170/184 | 2.1e-28 | 3.3e-29 | BETTER |
| medium | bba0 | +20.008 | [+17.559, +22.400] | 176/184 | 8.4e-37 | 3.3e-30 | BETTER |
| medium | hlsjs | +2.404 | [+1.827, +3.040] | 147/184 | 6.3e-13 | 1.1e-19 | BETTER |
| medium | festive | +4.737 | [+3.872, +5.622] | 149/184 | 7.5e-20 | 4.5e-22 | BETTER |
| medium | robustmpc | +0.937 | [+0.755, +1.130] | 147/184 | 9.1e-18 | 1.3e-20 | BETTER |
| hard | dashjs_throughput | +1.722 | [+1.477, +1.980] | 91/94 | 6.9e-23 | 2.6e-16 | BETTER |
| hard | bola | +1.017 | [+0.696, +1.360] | 72/94 | 7.4e-08 | 1.4e-08 | BETTER |
| hard | dashjs_dynamic | +2.074 | [+1.762, +2.395] | 89/94 | 2.2e-21 | 6.5e-16 | BETTER |
| hard | bba0 | +14.486 | [+11.543, +17.640] | 85/94 | 2.3e-14 | 1.6e-15 | BETTER |
| hard | hlsjs | +4.000 | [+2.525, +5.980] | 83/94 | 2.2e-05 | 6.3e-13 | BETTER |
| hard | festive | +2.712 | [+1.926, +3.530] | 76/94 | 4e-09 | 7.9e-11 | BETTER |
| hard | robustmpc | +1.181 | [+0.825, +1.543] | 81/94 | 9.7e-09 | 5.9e-11 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 1.940 | -0.979 | -4.451 | -10.307 |
| bola | 2.306 | 0.202 | -2.854 | -8.608 |
| dashjs_dynamic | 1.396 | -0.929 | -4.451 | -10.567 |
| bba0 | -14.123 | -17.068 | -40.825 | -52.224 |
| hlsjs | 0.469 | -0.553 | -8.027 | -17.608 |
| festive | -1.082 | 0.030 | -3.340 | -9.543 |
| robustmpc | 2.321 | -0.037 | -2.533 | -8.182 |
| D2_s3 | 3.363 | 0.207 | -2.002 | -7.587 |
| D1_s1 | 3.335 | 0.178 | -2.473 | -7.832 |
| D1_s2 | 3.306 | 0.240 | -2.195 | -7.963 |
| D2_s0 | 3.313 | 0.219 | -2.539 | -7.737 |
| D2_s1 | 3.339 | 0.180 | -2.425 | -7.799 |
| D2_s2 | 3.317 | 0.213 | -2.210 | -7.837 |
| D2_s4 | 3.303 | 0.149 | -2.348 | -7.768 |
| D3_s0 | 3.316 | 0.165 | -2.567 | -7.693 |
| D3_s1 | 3.332 | 0.170 | -2.571 | -7.748 |
| D3_s2 | 3.336 | 0.213 | -2.147 | -7.561 |
| D3_s3 | 3.360 | 0.202 | -2.097 | -7.587 |
| D3_s4 | 3.333 | 0.182 | -2.076 | -7.636 |

D2_s3 CVaR10 minus each competitor's: dashjs_throughput +2.720, bola +1.021, dashjs_dynamic +2.980, bba0 +44.636, hlsjs +10.021, festive +1.956, robustmpc +0.594

## Every benchmark metric, pooled (mean per session; last columns: D2_s3 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | D2_s3 | D1_s1 | D1_s2 | D2_s0 | D2_s1 | D2_s2 | D2_s4 | D3_s0 | D3_s1 | D3_s2 | D3_s3 | D3_s4 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.363 | 3.335 | 3.306 | 3.313 | 3.339 | 3.317 | 3.303 | 3.316 | 3.332 | 3.336 | 3.360 | 3.333 | +1.042 | 2.3e-32 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.597 | 4.608 | 4.603 | 4.576 | 4.594 | 4.595 | 4.577 | 4.563 | 4.576 | 4.568 | 4.577 | 4.569 | +0.931 | 2.6e-32 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.223 | -0.365 | -0.461 | -0.357 | -0.309 | -0.399 | -0.399 | -0.308 | -0.282 | -0.242 | -0.177 | -0.260 | +1.365 | 5.9e-24 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.631 | 1.641 | 1.640 | 1.646 | 1.640 | 1.640 | 1.634 | 1.643 | 1.633 | 1.639 | 1.624 | 1.637 | +0.117 | 7.3e-12 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.665 | 6.686 | 6.671 | 6.669 | 6.674 | 6.665 | 6.652 | 6.654 | 6.660 | 6.662 | 6.656 | 6.667 | +0.852 | 2.1e-33 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.649 | 2.654 | 2.655 | 2.651 | 2.656 | 2.655 | 2.651 | 2.649 | 2.658 | 2.653 | 2.654 | 2.652 | +0.118 | 5e-21 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.405 | 5.440 | 5.440 | 5.388 | 5.408 | 5.420 | 5.400 | 5.383 | 5.398 | 5.390 | 5.385 | 5.389 | +1.022 | 4.5e-37 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.549 | 0.563 | 0.564 | 0.561 | 0.556 | 0.558 | 0.553 | 0.564 | 0.557 | 0.559 | 0.547 | 0.555 | +0.084 | 8.6e-36 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 36.8% | 37.2% | 37.2% | 36.9% | 36.9% | 36.9% | 36.9% | 37.0% | 37.1% | 37.0% | 36.9% | 37.1% | +0.037 | 1.2e-09 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.191 | 3.355 | 3.451 | 3.312 | 3.280 | 3.378 | 3.358 | 3.245 | 3.231 | 3.180 | 3.119 | 3.200 | +0.218 | 0.94 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.689 | 0.765 | 0.754 | 0.779 | 0.730 | 0.723 | 0.730 | 0.744 | 0.734 | 0.730 | 0.668 | 0.706 | +0.021 | 0.74 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 29.4% | 32.2% | 33.6% | 33.2% | 31.5% | 32.5% | 33.2% | 31.8% | 30.8% | 32.2% | 28.4% | 31.5% | -0.003 | 0.94 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.014 | 0.015 | 0.015 | 0.015 | 0.014 | 0.015 | 0.015 | 0.014 | 0.014 | 0.014 | 0.014 | 0.014 | +0.001 | 0.94 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | -0.683 | 5.8e-31 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.325 | 9.363 | 9.491 | 9.239 | 9.242 | 9.349 | 9.100 | 9.675 | 9.661 | 9.813 | 9.772 | 9.388 | +3.149 | 2.4e-21 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.355 | 0.363 | 0.361 | 0.348 | 0.352 | 0.354 | 0.354 | 0.362 | 0.365 | 0.369 | 0.361 | 0.366 | +0.132 | 5.9e-24 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.405 | 5.440 | 5.440 | 5.388 | 5.408 | 5.420 | 5.400 | 5.383 | 5.398 | 5.390 | 5.385 | 5.389 | +1.022 | 4.5e-37 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.688 | 1.741 | 1.773 | 1.727 | 1.717 | 1.749 | 1.742 | 1.705 | 1.701 | 1.684 | 1.664 | 1.691 | -0.152 | 3.6e-11 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.355 | 0.363 | 0.361 | 0.348 | 0.352 | 0.354 | 0.354 | 0.362 | 0.365 | 0.369 | 0.361 | 0.366 | +0.132 | 5.9e-24 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.895 | 2.905 | 2.907 | 2.899 | 2.901 | 2.902 | 2.899 | 2.893 | 2.900 | 2.896 | 2.894 | 2.897 | +0.163 | 1.3e-18 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.315 | 4.287 | 4.286 | 4.285 | 4.298 | 4.296 | 4.292 | 4.294 | 4.301 | 4.299 | 4.322 | 4.302 | -0.005 | 0.0012 | worse |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.211 | 0.234 | 0.231 | 0.238 | 0.223 | 0.221 | 0.223 | 0.228 | 0.224 | 0.223 | 0.204 | 0.216 | +0.006 | 0.6 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.409 | 3.495 | 3.618 | 3.391 | 3.468 | 3.582 | 3.525 | 3.377 | 3.430 | 3.347 | 3.349 | 3.385 | -0.423 | 9.5e-13 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.551 | 3.674 | 3.656 | 3.536 | 3.624 | 3.629 | 3.532 | 3.447 | 3.619 | 3.546 | 3.512 | 3.543 | +1.647 | 2.2e-12 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 22.3% | 21.7% | 21.2% | 21.0% | 21.7% | 21.2% | 22.2% | 20.9% | 21.9% | 21.6% | 22.7% | 22.5% | +0.037 | 4.9e-10 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.886 | 1.973 | 1.934 | 1.792 | 1.965 | 1.927 | 1.868 | 1.768 | 1.920 | 1.843 | 1.836 | 1.862 | +0.614 | 8e-35 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.789 | 3.730 | 3.813 | 3.671 | 3.623 | 3.737 | 3.474 | 3.948 | 3.965 | 4.083 | 4.104 | 3.664 | +2.678 | 1.8e-30 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 132.553 | 133.410 | 133.412 | 132.149 | 132.625 | 132.915 | 132.424 | 132.025 | 132.384 | 132.183 | 132.070 | 132.160 | +25.074 | 4.6e-37 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.255 | 11.130 | 11.143 | 11.147 | 11.187 | 11.186 | 11.202 | 11.146 | 11.194 | 11.191 | 11.274 | 11.200 | -0.430 | 2.2e-20 | worse |
| decision time ms | 0.018 | 0.022 | 0.025 | 0.018 | 0.020 | 0.022 | 1.786 | 19.277 | 19.302 | 19.327 | 19.304 | 19.310 | 19.299 | 19.284 | 19.271 | 19.278 | 19.270 | 19.281 | 19.256 | +17.491 | 1.2e-47 | worse |

## Mean QoE per part of the development pool

| controller | v1_val (n=73) | external (n=126) | v1_test (n=90) |
|---|---|---|---|
| dashjs_throughput | 3.428 | -0.276 | 3.836 |
| bola | 3.415 | 0.529 | 3.896 |
| dashjs_dynamic | 2.583 | -0.508 | 3.099 |
| bba0 | -5.585 | -26.620 | -3.553 |
| hlsjs | 0.706 | -1.217 | 2.637 |
| festive | -0.792 | -1.055 | -1.356 |
| robustmpc | 3.517 | 0.414 | 4.020 |
| D1_s1 | 5.033 | 0.901 | 5.366 |
| D1_s2 | 5.033 | 0.934 | 5.226 |
| D2_s0 | 5.015 | 0.842 | 5.393 |
| D2_s1 | 5.047 | 0.901 | 5.367 |
| D2_s2 | 5.067 | 0.922 | 5.250 |
| D2_s3 | 5.011 | 0.972 | 5.373 |
| D2_s4 | 4.992 | 0.914 | 5.278 |
| D3_s0 | 5.025 | 0.867 | 5.358 |
| D3_s1 | 4.993 | 0.889 | 5.405 |
| D3_s2 | 5.010 | 0.925 | 5.356 |
| D3_s3 | 4.983 | 0.938 | 5.433 |
| D3_s4 | 4.978 | 0.935 | 5.355 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| D1_s1 | 3.335 | 14.542 | 3.797 | 1.120 | 14/14 | 2 |
| D1_s2 | 3.306 | 14.536 | 3.776 | 1.072 | 14/14 | 1 |
| D2_s0 | 3.313 | 14.482 | 3.767 | 1.117 | 14/14 | 0 |
| D2_s1 | 3.339 | 14.531 | 3.797 | 1.133 | 14/14 | 3 |
| D2_s2 | 3.317 | 14.526 | 3.776 | 1.106 | 14/14 | 2 |
| D2_s3 | 3.363 | 14.513 | 3.859 | 1.088 | 14/14 | 1 |
| D2_s4 | 3.303 | 14.483 | 3.766 | 1.089 | 14/14 | 3 |
| D3_s0 | 3.316 | 14.461 | 3.775 | 1.113 | 14/14 | 1 |
| D3_s1 | 3.332 | 14.508 | 3.785 | 1.138 | 14/14 | 3 |
| D3_s2 | 3.336 | 14.504 | 3.810 | 1.104 | 14/14 | 1 |
| D3_s3 | 3.360 | 14.502 | 3.824 | 1.147 | 14/14 | 2 |
| D3_s4 | 3.333 | 14.464 | 3.814 | 1.088 | 14/14 | 0 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | D1_s1 | D1_s2 | D2_s0 | D2_s1 | D2_s2 | D2_s3 | D2_s4 | D3_s0 | D3_s1 | D3_s2 | D3_s3 | D3_s4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.355 | 3.451 | 3.312 | 3.280 | 3.378 | 3.191 | 3.358 | 3.245 | 3.231 | 3.180 | 3.119 | 3.200 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.765 | 0.754 | 0.779 | 0.730 | 0.723 | 0.689 | 0.730 | 0.744 | 0.734 | 0.730 | 0.668 | 0.706 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.322 | 0.336 | 0.332 | 0.315 | 0.325 | 0.294 | 0.332 | 0.318 | 0.308 | 0.322 | 0.284 | 0.315 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.495 | 3.618 | 3.391 | 3.468 | 3.582 | 3.409 | 3.525 | 3.377 | 3.430 | 3.347 | 3.349 | 3.385 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.363 | 9.491 | 9.239 | 9.242 | 9.349 | 9.325 | 9.100 | 9.675 | 9.661 | 9.813 | 9.772 | 9.388 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.363 | 0.361 | 0.348 | 0.352 | 0.354 | 0.355 | 0.354 | 0.362 | 0.365 | 0.369 | 0.361 | 0.366 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.730 | 3.813 | 3.671 | 3.623 | 3.737 | 3.789 | 3.474 | 3.948 | 3.965 | 4.083 | 4.104 | 3.664 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.440 | 5.440 | 5.388 | 5.408 | 5.420 | 5.405 | 5.400 | 5.383 | 5.398 | 5.390 | 5.385 | 5.389 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.654 | 2.655 | 2.651 | 2.656 | 2.655 | 2.649 | 2.651 | 2.649 | 2.658 | 2.653 | 2.654 | 2.652 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.365 | -0.461 | -0.357 | -0.309 | -0.399 | -0.223 | -0.399 | -0.308 | -0.282 | -0.242 | -0.177 | -0.260 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.641 | 1.640 | 1.646 | 1.640 | 1.640 | 1.631 | 1.634 | 1.643 | 1.633 | 1.639 | 1.624 | 1.637 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.972 | 2.945 | 2.965 | 2.987 | 2.963 | 3.008 | 2.949 | 2.954 | 2.967 | 2.967 | 2.998 | 2.967 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.245 | 2.223 | 2.269 | 2.283 | 2.254 | 2.299 | 2.241 | 2.229 | 2.236 | 2.229 | 2.276 | 2.236 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| D1_s1 | 2 | 14 | 13 |
| D1_s2 | 1 | 14 | 15 |
| D2_s0 | 0 | 15 | 10 |
| D2_s1 | 3 | 14 | 11 |
| D2_s2 | 2 | 14 | 12 |
| D2_s3 | 1 | 14 | 7 |
| D2_s4 | 3 | 14 | 11 |
| D3_s0 | 1 | 15 | 9 |
| D3_s1 | 3 | 15 | 8 |
| D3_s2 | 1 | 17 | 7 |
| D3_s3 | 2 | 17 | 2 |
| D3_s4 | 0 | 14 | 10 |

### D1_s1: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.008
* scenario norway_3g:tram per-session vs bola: won 49/107, median -0.008
* secondary, significantly worse: switches vs dashjs_throughput: +3.824 (p 1.2e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.242 (p 0.00074)
* secondary, significantly worse: switches vs hlsjs: +7.170 (p 4.5e-40)
* secondary, significantly worse: switches vs festive: +5.896 (p 1.2e-42)
* secondary, significantly worse: switches vs robustmpc: +3.187 (p 4.7e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.138 (p 1.4e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.254 (p 2.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.324 (p 5.2e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.141 (p 3.2e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.460 (p 6.9e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.633 (p 2.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.509 (p 2.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.619 (p 6.6e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.122 (p 0.00065)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.038 (p 0.87)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.383 (p 0.25)
* secondary, worse mean (n.s.): stall events vs bola: +0.014 (p 0.62)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.097 (p 0.052)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.032 (p 0.55)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.227 (p 0.62)
* secondary, worse mean (n.s.): switches vs bola: +0.329 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs bola: +0.159 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.346 (p 0.079)

### D1_s2: failed checks

* scenario norway_3g:tram per-session vs bola: won 53/107, median +0.000
* secondary, significantly worse: switches vs dashjs_throughput: +3.952 (p 2.4e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.370 (p 0.00046)
* secondary, significantly worse: switches vs hlsjs: +7.298 (p 5.2e-40)
* secondary, significantly worse: switches vs festive: +6.024 (p 2.1e-42)
* secondary, significantly worse: switches vs robustmpc: +3.315 (p 6.9e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.135 (p 8.4e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.252 (p 3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.322 (p 4.3e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.139 (p 3.6e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.543 (p 1.6e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.716 (p 7.7e-39)
* secondary, significantly worse: oscillations vs festive: +3.592 (p 7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.702 (p 1.5e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.122 (p 0.00021)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.133 (p 0.77)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.017 (p 0.71)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.479 (p 0.23)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.82)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.087 (p 0.054)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.003 (p 0.92)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.035 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.028 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.048 (p 0.082)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.038 (p 0.2)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.154 (p 0.22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.350 (p 0.61)
* secondary, worse mean (n.s.): switches vs bola: +0.457 (p 0.1)
* secondary, worse mean (n.s.): oscillations vs bola: +0.242 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.429 (p 0.063)

### D2_s0: failed checks

* none
* secondary, significantly worse: stall events vs robustmpc: +0.111 (p 0.035)
* secondary, significantly worse: switches vs dashjs_throughput: +3.699 (p 3.3e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.118 (p 0.0019)
* secondary, significantly worse: switches vs hlsjs: +7.045 (p 2.2e-40)
* secondary, significantly worse: switches vs festive: +5.772 (p 3.4e-43)
* secondary, significantly worse: switches vs robustmpc: +3.062 (p 4.2e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.122 (p 1.5e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.239 (p 2.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.309 (p 9.2e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.126 (p 2.1e-23)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.401 (p 1e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.574 (p 2.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.450 (p 4.2e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.561 (p 3.7e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.173 (p 9.8e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.339 (p 0.37)
* secondary, worse mean (n.s.): stall events vs bola: +0.028 (p 0.7)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.031 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.36)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.045 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.035 (p 0.24)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.123 (p 0.86)
* secondary, worse mean (n.s.): switches vs bola: +0.204 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs bola: +0.100 (p 0.26)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.287 (p 0.13)

### D2_s1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.050
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.008
* scenario norway_3g:tram per-session vs bola: won 49/107, median -0.006
* secondary, significantly worse: switches vs dashjs_throughput: +3.702 (p 3.8e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.121 (p 0.0017)
* secondary, significantly worse: switches vs hlsjs: +7.048 (p 5.3e-40)
* secondary, significantly worse: switches vs festive: +5.775 (p 1.1e-42)
* secondary, significantly worse: switches vs robustmpc: +3.066 (p 1.8e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.126 (p 1.5e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.243 (p 2.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.313 (p 6.9e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.130 (p 5.1e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.353 (p 1.1e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.526 (p 1.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.401 (p 2e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.512 (p 5.6e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.154 (p 4.1e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.307 (p 0.55)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.062 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.014 (p 0.6)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.007 (p 0.81)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.028 (p 0.35)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.57)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.004 (p 0.79)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.200 (p 0.82)
* secondary, worse mean (n.s.): switches vs bola: +0.208 (p 0.3)
* secondary, worse mean (n.s.): oscillations vs bola: +0.052 (p 0.32)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.239 (p 0.15)

### D2_s2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.008
* secondary, significantly worse: switches vs dashjs_throughput: +3.810 (p 3.5e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.228 (p 0.00095)
* secondary, significantly worse: switches vs hlsjs: +7.156 (p 6.8e-40)
* secondary, significantly worse: switches vs festive: +5.882 (p 2.5e-42)
* secondary, significantly worse: switches vs robustmpc: +3.173 (p 6.7e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.128 (p 3.7e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.245 (p 3.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.315 (p 9e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.132 (p 4.6e-23)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.467 (p 5.4e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.640 (p 2.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.516 (p 2.6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.626 (p 7.4e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.142 (p 3.3e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.060 (p 0.85)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.405 (p 0.39)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.055 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.024 (p 0.35)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.017 (p 0.52)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.038 (p 0.17)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.028 (p 0.35)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.119 (p 0.4)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.314 (p 0.77)
* secondary, worse mean (n.s.): switches vs bola: +0.315 (p 0.18)
* secondary, worse mean (n.s.): oscillations vs bola: +0.166 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.353 (p 0.097)

### D2_s3: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.010
* secondary, significantly worse: switches vs dashjs_throughput: +3.785 (p 1.6e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.204 (p 0.0019)
* secondary, significantly worse: switches vs hlsjs: +7.131 (p 5.1e-40)
* secondary, significantly worse: switches vs festive: +5.858 (p 5.6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.149 (p 2.4e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.129 (p 4.6e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.245 (p 3.7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.315 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.132 (p 5.8e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.519 (p 7e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.692 (p 1.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.567 (p 3.4e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.678 (p 1.8e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.157 (p 1.3e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.218 (p 0.94)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.021 (p 0.7)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.85)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.141 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.291 (p 0.26)
* secondary, worse mean (n.s.): oscillations vs bola: +0.218 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.405 (p 0.09)

### D2_s4: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:bus per-session vs bola: won 5/11, median -0.004
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.004
* secondary, significantly worse: switches vs dashjs_throughput: +3.561 (p 2.7e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.979 (p 0.0037)
* secondary, significantly worse: switches vs hlsjs: +6.907 (p 1.5e-40)
* secondary, significantly worse: switches vs festive: +5.633 (p 3.5e-43)
* secondary, significantly worse: switches vs robustmpc: +2.924 (p 1.2e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.128 (p 3.5e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.245 (p 3.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.315 (p 1.2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.132 (p 1.5e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.204 (p 8.8e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.377 (p 4.2e-39)
* secondary, significantly worse: oscillations vs festive: +3.253 (p 1.4e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.363 (p 6.5e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.162 (p 1.3e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.041 (p 0.81)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.386 (p 0.49)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.062 (p 0.17)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.031 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.37)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.045 (p 0.087)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.035 (p 0.23)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.061 (p 0.24)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.257 (p 0.66)
* secondary, worse mean (n.s.): switches vs bola: +0.066 (p 0.44)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.090 (p 0.26)

### D3_s0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* secondary, significantly worse: switches vs dashjs_throughput: +4.135 (p 1.2e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.554 (p 8.6e-05)
* secondary, significantly worse: switches vs hlsjs: +7.481 (p 5e-41)
* secondary, significantly worse: switches vs festive: +6.208 (p 6.9e-44)
* secondary, significantly worse: switches vs robustmpc: +3.498 (p 1.9e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.136 (p 1.2e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.253 (p 1.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.323 (p 4.3e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.140 (p 4e-26)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.678 (p 6.1e-29)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.564 (p 0.023)
* secondary, significantly worse: oscillations vs hlsjs: +3.851 (p 4.2e-39)
* secondary, significantly worse: oscillations vs festive: +3.727 (p 7.5e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.837 (p 2.9e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.178 (p 1e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.272 (p 0.51)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.076 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.5)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.7)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.031 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.021 (p 0.49)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.109 (p 0.89)
* secondary, worse mean (n.s.): switches vs bola: +0.640 (p 0.057)
* secondary, worse mean (n.s.): oscillations vs bola: +0.377 (p 0.063)

### D3_s1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.050
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.012
* scenario norway_3g:tram per-session vs bola: won 42/107, median -0.018
* secondary, significantly worse: switches vs dashjs_throughput: +4.121 (p 2e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.540 (p 0.00014)
* secondary, significantly worse: switches vs hlsjs: +7.467 (p 1.5e-40)
* secondary, significantly worse: switches vs festive: +6.194 (p 1.9e-43)
* secondary, significantly worse: switches vs robustmpc: +3.484 (p 2.7e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.139 (p 2.1e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.256 (p 1.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.326 (p 7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.143 (p 6.8e-27)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.696 (p 8.5e-29)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.581 (p 0.024)
* secondary, significantly worse: oscillations vs hlsjs: +3.869 (p 6e-39)
* secondary, significantly worse: oscillations vs festive: +3.744 (p 8.1e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.855 (p 7.1e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.164 (p 3.1e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.259 (p 0.58)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.066 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.82)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.021 (p 0.49)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.76)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.162 (p 0.93)
* secondary, worse mean (n.s.): switches vs bola: +0.626 (p 0.069)
* secondary, worse mean (n.s.): oscillations vs bola: +0.394 (p 0.069)

### D3_s2: failed checks

* scenario norway_3g:tram per-session vs bola: won 53/107, median +0.000
* secondary, significantly worse: switches vs dashjs_throughput: +4.273 (p 1.5e-34)
* secondary, significantly worse: switches vs bola: +0.779 (p 0.028)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.692 (p 3e-05)
* secondary, significantly worse: switches vs hlsjs: +7.619 (p 5.8e-41)
* secondary, significantly worse: switches vs festive: +6.346 (p 4.3e-44)
* secondary, significantly worse: switches vs robustmpc: +3.637 (p 1.6e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.143 (p 5.6e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.260 (p 1.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.330 (p 4.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.147 (p 1.4e-26)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.813 (p 2.4e-30)
* secondary, significantly worse: oscillations vs bola: +0.512 (p 0.028)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.699 (p 0.012)
* secondary, significantly worse: oscillations vs hlsjs: +3.986 (p 1.9e-39)
* secondary, significantly worse: oscillations vs festive: +3.862 (p 3.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.972 (p 8.6e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.172 (p 1.7e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.207 (p 0.88)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.062 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.079 (p 0.84)

### D3_s3: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 48/107, median -0.010
* secondary, significantly worse: switches vs dashjs_throughput: +4.232 (p 7.5e-33)
* secondary, significantly worse: switches vs bola: +0.737 (p 0.043)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.651 (p 7.2e-05)
* secondary, significantly worse: switches vs hlsjs: +7.578 (p 1.3e-40)
* secondary, significantly worse: switches vs festive: +6.304 (p 3e-44)
* secondary, significantly worse: switches vs robustmpc: +3.595 (p 2.1e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.135 (p 1.4e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.252 (p 2.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.322 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.139 (p 1.8e-26)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.834 (p 2.9e-29)
* secondary, significantly worse: oscillations vs bola: +0.533 (p 0.028)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.720 (p 0.0078)
* secondary, significantly worse: oscillations vs hlsjs: +4.007 (p 1.1e-38)
* secondary, significantly worse: oscillations vs festive: +3.882 (p 9e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.993 (p 1.4e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.177 (p 2.2e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.147 (p 0.61)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.081 (p 0.65)

### D3_s4: failed checks

* none
* secondary, significantly worse: switches vs dashjs_throughput: +3.848 (p 1.5e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.266 (p 0.00052)
* secondary, significantly worse: switches vs hlsjs: +7.194 (p 8.7e-41)
* secondary, significantly worse: switches vs festive: +5.920 (p 6.4e-44)
* secondary, significantly worse: switches vs robustmpc: +3.211 (p 1.4e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.140 (p 4.7e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.257 (p 2.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.327 (p 8.2e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.143 (p 2.6e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.394 (p 1.7e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.567 (p 8.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.443 (p 1.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.554 (p 5.3e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.173 (p 1.7e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.227 (p 0.88)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.038 (p 0.45)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.007 (p 0.82)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.028 (p 0.33)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.56)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.117 (p 0.87)
* secondary, worse mean (n.s.): switches vs bola: +0.353 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs bola: +0.093 (p 0.24)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.280 (p 0.097)
