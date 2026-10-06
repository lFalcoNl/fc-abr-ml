# Development run d1 (VALIDATION windows only)

| controller | belgium_4g:car (easy) | belgium_4g:bus (easy) | belgium_4g:tram (medium) | ireland_5g:static (medium) | norway_3g:bus (medium) | norway_3g:train (hard) | ireland_5g:driving (hard) | norway_3g:ferry (hard) | norway_3g:metro (hard) | norway_3g:car (hard) | pooled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 12.943 | 13.832 | 12.814 | 12.901 | -2.435 | -3.612 | 5.427 | -3.270 | -6.020 | -2.094 | 3.428 |
| bola | 11.150 | 12.615 | 11.397 | 10.720 | -0.628 | -2.018 | 4.469 | -1.641 | -4.532 | 0.433 | 3.415 |
| dashjs_dynamic | 11.249 | 12.835 | 11.301 | 10.526 | -2.444 | -3.264 | 4.132 | -3.270 | -6.021 | -2.094 | 2.583 |
| bba0 | 12.500 | 13.886 | 12.495 | 12.470 | -16.197 | -29.640 | 5.589 | -20.572 | -27.418 | -12.044 | -5.585 |
| hlsjs | 11.244 | 12.881 | 11.269 | 11.004 | -4.511 | -3.127 | -1.847 | -5.438 | -6.669 | -0.589 | 0.706 |
| festive | 0.137 | 0.224 | 0.072 | 0.663 | -0.531 | -2.908 | 0.972 | -1.627 | -5.146 | 0.423 | -0.792 |
| robustmpc | 12.778 | 13.020 | 12.019 | 11.232 | -0.878 | -2.106 | 4.550 | -1.726 | -5.200 | 0.476 | 3.517 |
| rc#0 | 10.941 | 11.109 | 10.498 | 8.892 | 0.085 | -1.543 | 3.136 | -1.459 | -4.599 | 0.102 | 2.798 |
| rc#1 | 10.649 | 11.347 | 10.496 | 9.855 | 0.065 | -1.339 | 3.581 | -1.442 | -4.631 | 0.053 | 3.078 |
| rc#2 | 10.730 | 10.912 | 10.436 | 9.337 | 0.072 | -1.584 | 3.800 | -1.403 | -4.608 | 0.061 | 3.007 |
| rc_reg#0 | 10.860 | 11.109 | 10.498 | 8.774 | 0.082 | -1.543 | 3.015 | -1.459 | -4.599 | 0.102 | 2.747 |
| rc_reg#1 | 10.649 | 11.250 | 10.442 | 9.534 | 0.065 | -1.339 | 3.571 | -1.443 | -4.631 | 0.053 | 3.015 |
| rc_reg#2 | 10.812 | 10.943 | 10.436 | 9.117 | 0.072 | -1.584 | 3.722 | -1.403 | -4.608 | 0.061 | 2.957 |
| rc_a03#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| rc_fixed#0 | 10.384 | 10.783 | 10.253 | 8.265 | 0.059 | -1.533 | 2.858 | -1.496 | -4.615 | 0.049 | 2.570 |
| rc_quant#0 | 10.733 | 11.287 | 10.345 | 9.008 | 0.065 | -1.186 | 3.273 | -1.334 | -4.618 | 0.110 | 2.895 |
| rc_emp#0 | 13.202 | 13.113 | 12.016 | 12.034 | -0.213 | -2.482 | 4.636 | -1.560 | -4.699 | 0.518 | 3.793 |

rc#0: beats the best competitor in 3/10 scenarios
rc#1: beats the best competitor in 3/10 scenarios
rc#2: beats the best competitor in 3/10 scenarios
rc_reg#0: beats the best competitor in 3/10 scenarios
rc_reg#1: beats the best competitor in 3/10 scenarios
rc_reg#2: beats the best competitor in 3/10 scenarios
rc_a03#0: beats the best competitor in 8/10 scenarios
rc_fixed#0: beats the best competitor in 3/10 scenarios
rc_quant#0: beats the best competitor in 3/10 scenarios
rc_emp#0: beats the best competitor in 4/10 scenarios
