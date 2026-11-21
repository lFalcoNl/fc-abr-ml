# Development run d2 (VALIDATION windows only)

| controller | belgium_4g:car (easy) | belgium_4g:bus (easy) | belgium_4g:tram (medium) | ireland_5g:static (medium) | norway_3g:bus (medium) | norway_3g:train (hard) | ireland_5g:driving (hard) | norway_3g:ferry (hard) | norway_3g:metro (hard) | norway_3g:car (hard) | pooled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 12.943 | 13.832 | 12.814 | 12.901 | -2.435 | -3.612 | 5.427 | -3.270 | -6.020 | -2.094 | 3.428 |
| bola | 11.150 | 12.615 | 11.397 | 10.720 | -0.628 | -2.018 | 4.469 | -1.641 | -4.532 | 0.433 | 3.415 |
| dashjs_dynamic | 11.249 | 12.835 | 11.301 | 10.526 | -2.444 | -3.264 | 4.132 | -3.270 | -6.021 | -2.094 | 2.583 |
| bba0 | 12.500 | 13.886 | 12.495 | 12.470 | -16.197 | -29.640 | 5.589 | -20.572 | -27.418 | -12.044 | -5.585 |
| hlsjs | 11.244 | 12.881 | 11.269 | 11.004 | -4.511 | -3.127 | -1.847 | -5.438 | -6.669 | -0.589 | 0.706 |
| festive | 0.137 | 0.224 | 0.072 | 0.663 | -0.531 | -2.908 | 0.972 | -1.627 | -5.146 | 0.423 | -0.792 |
| robustmpc | 12.778 | 13.020 | 12.019 | 11.232 | -0.878 | -2.106 | 4.550 | -1.726 | -5.200 | 0.476 | 3.517 |
| rc#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| rc#1 | 14.443 | 14.283 | 13.899 | 13.893 | 0.110 | -1.291 | 6.387 | -1.252 | -4.600 | 0.149 | 4.896 |
| rc#2 | 14.463 | 14.302 | 13.944 | 13.872 | 0.138 | -1.687 | 6.626 | -1.251 | -4.579 | 0.178 | 4.919 |
| rc_reg#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| rc_reg#1 | 14.443 | 14.283 | 13.899 | 13.893 | 0.110 | -1.291 | 6.387 | -1.252 | -4.600 | 0.149 | 4.896 |
| rc_reg#2 | 14.463 | 14.302 | 13.944 | 13.872 | 0.138 | -1.687 | 6.626 | -1.251 | -4.579 | 0.178 | 4.919 |
| rc_a05#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| rc_tw#0 | 14.412 | 14.375 | 14.067 | 13.854 | -0.002 | -1.528 | 6.477 | -1.237 | -4.549 | 0.196 | 4.898 |
| rc_eta1#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| rc_fixed#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| rc_quant#0 | 14.226 | 14.103 | 13.488 | 13.401 | -0.553 | -2.101 | 6.055 | -1.289 | -4.566 | 0.369 | 4.570 |
| rc_emp#0 | 13.202 | 13.113 | 12.343 | 12.080 | -0.213 | -2.307 | 4.664 | -1.564 | -5.077 | 0.518 | 3.795 |

rc#0: beats the best competitor in 8/10 scenarios
rc#1: beats the best competitor in 8/10 scenarios
rc#2: beats the best competitor in 8/10 scenarios
rc_reg#0: beats the best competitor in 8/10 scenarios
rc_reg#1: beats the best competitor in 8/10 scenarios
rc_reg#2: beats the best competitor in 8/10 scenarios
rc_a05#0: beats the best competitor in 8/10 scenarios
rc_tw#0: beats the best competitor in 8/10 scenarios
rc_eta1#0: beats the best competitor in 8/10 scenarios
rc_fixed#0: beats the best competitor in 8/10 scenarios
rc_quant#0: beats the best competitor in 6/10 scenarios
rc_emp#0: beats the best competitor in 4/10 scenarios
