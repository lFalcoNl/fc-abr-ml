# Development run d4 (VALIDATION windows only)

| controller | belgium_4g:car (easy) | belgium_4g:bus (easy) | belgium_4g:tram (medium) | ireland_5g:static (medium) | norway_3g:bus (medium) | norway_3g:train (hard) | ireland_5g:driving (hard) | norway_3g:ferry (hard) | norway_3g:metro (hard) | norway_3g:car (hard) | pooled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 12.943 | 13.832 | 12.814 | 12.901 | -2.435 | -3.612 | 5.427 | -3.270 | -6.020 | -2.094 | 3.428 |
| bola | 11.150 | 12.615 | 11.397 | 10.720 | -0.628 | -2.018 | 4.469 | -1.641 | -4.532 | 0.433 | 3.415 |
| dashjs_dynamic | 11.249 | 12.835 | 11.301 | 10.526 | -2.444 | -3.264 | 4.132 | -3.270 | -6.021 | -2.094 | 2.583 |
| bba0 | 12.500 | 13.886 | 12.495 | 12.470 | -16.197 | -29.640 | 5.589 | -20.572 | -27.418 | -12.044 | -5.585 |
| hlsjs | 11.244 | 12.881 | 11.269 | 11.004 | -4.511 | -3.127 | -1.847 | -5.438 | -6.669 | -0.589 | 0.706 |
| festive | 0.137 | 0.224 | 0.072 | 0.663 | -0.531 | -2.908 | 0.972 | -1.627 | -5.146 | 0.423 | -0.792 |
| robustmpc | 12.778 | 13.020 | 12.019 | 11.232 | -0.878 | -2.106 | 4.550 | -1.726 | -5.200 | 0.476 | 3.517 |
| ml#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| ml_e1#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| ml_e2#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| x15_e2#0 | 14.905 | 14.572 | 14.668 | 14.365 | -0.021 | -2.773 | 5.584 | -1.273 | -4.477 | 0.453 | 4.714 |
| x20_e1#0 | 14.900 | 14.649 | 14.679 | 14.451 | -3.804 | -3.747 | 1.450 | -3.132 | -5.589 | -0.407 | 2.927 |
| x20_e2#0 | 14.900 | 14.649 | 14.679 | 14.420 | -3.804 | -3.422 | 2.625 | -2.582 | -5.589 | -0.407 | 3.317 |
| x20_glob#0 | 14.900 | 14.649 | 14.679 | 14.451 | -3.804 | -3.747 | 0.611 | -3.419 | -5.589 | -0.407 | 2.684 |
| x20_fixed#0 | 14.900 | 14.649 | 14.679 | 14.451 | -3.804 | -3.747 | 0.505 | -3.419 | -5.589 | -0.407 | 2.659 |

ml#0: beats the best competitor in 8/10 scenarios
ml_e1#0: beats the best competitor in 8/10 scenarios
ml_e2#0: beats the best competitor in 8/10 scenarios
x15_e2#0: beats the best competitor in 7/10 scenarios
x20_e1#0: beats the best competitor in 4/10 scenarios
x20_e2#0: beats the best competitor in 4/10 scenarios
x20_glob#0: beats the best competitor in 4/10 scenarios
x20_fixed#0: beats the best competitor in 4/10 scenarios

## Stall budget streams of ml#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.412 |
| belgium_4g:car | volatile | 9 | 0.0000 | 0.030 | 5.7778 | 0 | 5.8078 | yes |  |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes | 14.406 |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |  |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.067 |
| belgium_4g:tram | volatile | 10 | 0.0000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |  |
| ireland_5g:static | global | 552 | 0.0036 | 0.030 | 0.0942 | 0 | 0.1242 | yes | 13.874 |
| ireland_5g:static | volatile | 344 | 0.0029 | 0.030 | 0.1512 | 0 | 0.1812 | yes |  |
| ireland_5g:static | after_stall | 5 | 0.2000 | 0.030 | 10.4000 | 0 | 10.4300 | yes |  |
| ireland_5g:static | low_buffer | 3 | 0.0000 | 0.030 | 17.3333 | 0 | 17.3633 | yes |  |
| norway_3g:bus | global | 276 | 0.0036 | 0.030 | 0.1884 | 0 | 0.2184 | yes | 0.110 |
| norway_3g:bus | low_level | 24 | 0.0000 | 0.030 | 2.1667 | 0 | 2.1967 | yes |  |
| norway_3g:bus | volatile | 25 | 0.0400 | 0.030 | 2.0800 | 0 | 2.1100 | yes |  |
| norway_3g:bus | after_stall | 3 | 0.0000 | 0.030 | 17.3333 | 0 | 17.3633 | yes |  |
| norway_3g:bus | low_buffer | 2 | 0.5000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |  |
| norway_3g:train | global | 322 | 0.0280 | 0.030 | 0.1615 | 0 | 0.1915 | yes | -1.286 |
| norway_3g:train | low_level | 163 | 0.0491 | 0.030 | 0.3190 | 0 | 0.3490 | yes |  |
| norway_3g:train | volatile | 65 | 0.0769 | 0.030 | 0.8000 | 0 | 0.8300 | yes |  |
| norway_3g:train | after_stall | 22 | 0.1818 | 0.030 | 2.3636 | 0 | 2.3936 | yes |  |
| norway_3g:train | low_buffer | 19 | 0.2632 | 0.030 | 2.7368 | 0 | 2.7668 | yes |  |
| ireland_5g:driving | global | 782 | 0.0128 | 0.030 | 0.0665 | 0 | 0.0965 | yes | 6.478 |
| ireland_5g:driving | volatile | 354 | 0.0141 | 0.030 | 0.1469 | 0 | 0.1769 | yes |  |
| ireland_5g:driving | after_stall | 26 | 0.0385 | 0.030 | 2.0000 | 0 | 2.0300 | yes |  |
| ireland_5g:driving | low_buffer | 20 | 0.0500 | 0.030 | 2.6000 | 0 | 2.6300 | yes |  |
| norway_3g:ferry | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -1.268 |
| norway_3g:ferry | low_level | 176 | 0.0227 | 0.030 | 0.2955 | 0 | 0.3255 | yes |  |
| norway_3g:ferry | volatile | 92 | 0.0326 | 0.030 | 0.5652 | 0 | 0.5952 | yes |  |
| norway_3g:ferry | after_stall | 9 | 0.3333 | 0.030 | 5.7778 | 0 | 5.8078 | yes |  |
| norway_3g:ferry | low_buffer | 11 | 0.2727 | 0.030 | 4.7273 | 0 | 4.7573 | yes |  |
| norway_3g:metro | global | 368 | 0.0435 | 0.030 | 0.1413 | 0 | 0.1713 | yes | -4.970 |
| norway_3g:metro | low_level | 139 | 0.1007 | 0.030 | 0.3741 | 0 | 0.4041 | yes |  |
| norway_3g:metro | volatile | 30 | 0.2667 | 0.030 | 1.7333 | 0 | 1.7633 | yes |  |
| norway_3g:metro | after_stall | 17 | 0.7647 | 0.030 | 3.0588 | 0 | 3.0888 | yes |  |
| norway_3g:metro | low_buffer | 17 | 0.8235 | 0.030 | 3.0588 | 0 | 3.0888 | yes |  |
| norway_3g:car | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes | 0.171 |
| norway_3g:car | low_level | 2 | 0.0000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |  |
| all scenarios, one client | global | 3358 | 0.0128 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.884 |
| all scenarios, one client | low_level | 504 | 0.0516 | 0.030 | 0.1032 | 0 | 0.1332 | yes |  |
| all scenarios, one client | volatile | 941 | 0.0244 | 0.030 | 0.0553 | 0 | 0.0853 | yes |  |
| all scenarios, one client | after_stall | 82 | 0.2683 | 0.030 | 0.6341 | 0 | 0.6641 | yes |  |
| all scenarios, one client | low_buffer | 72 | 0.3333 | 0.030 | 0.7222 | 0 | 0.7522 | yes |  |

## Stall budget streams of ml_e1#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.412 |
| belgium_4g:car | volatile | 9 | 0.0000 | 0.030 | 2.8889 | 0 | 2.9189 | yes |  |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes | 14.406 |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.030 | 2.1667 | 0 | 2.1967 | yes |  |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.067 |
| belgium_4g:tram | volatile | 10 | 0.0000 | 0.030 | 2.6000 | 0 | 2.6300 | yes |  |
| ireland_5g:static | global | 552 | 0.0036 | 0.030 | 0.0942 | 0 | 0.1242 | yes | 13.874 |
| ireland_5g:static | volatile | 344 | 0.0029 | 0.030 | 0.0756 | 0 | 0.1056 | yes |  |
| ireland_5g:static | after_stall | 5 | 0.2000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |  |
| ireland_5g:static | low_buffer | 3 | 0.0000 | 0.030 | 8.6667 | 0 | 8.6967 | yes |  |
| norway_3g:bus | global | 276 | 0.0036 | 0.030 | 0.1884 | 0 | 0.2184 | yes | 0.110 |
| norway_3g:bus | low_level | 24 | 0.0000 | 0.030 | 1.0833 | 0 | 1.1133 | yes |  |
| norway_3g:bus | volatile | 25 | 0.0400 | 0.030 | 1.0400 | 0 | 1.0700 | yes |  |
| norway_3g:bus | after_stall | 3 | 0.0000 | 0.030 | 8.6667 | 0 | 8.6967 | yes |  |
| norway_3g:bus | low_buffer | 2 | 0.5000 | 0.030 | 13.0000 | 0 | 13.0300 | yes |  |
| norway_3g:train | global | 322 | 0.0280 | 0.030 | 0.1615 | 0 | 0.1915 | yes | -1.286 |
| norway_3g:train | low_level | 163 | 0.0491 | 0.030 | 0.1595 | 0 | 0.1895 | yes |  |
| norway_3g:train | volatile | 65 | 0.0769 | 0.030 | 0.4000 | 0 | 0.4300 | yes |  |
| norway_3g:train | after_stall | 22 | 0.1818 | 0.030 | 1.1818 | 0 | 1.2118 | yes |  |
| norway_3g:train | low_buffer | 19 | 0.2632 | 0.030 | 1.3684 | 0 | 1.3984 | yes |  |
| ireland_5g:driving | global | 782 | 0.0128 | 0.030 | 0.0665 | 0 | 0.0965 | yes | 6.478 |
| ireland_5g:driving | volatile | 354 | 0.0141 | 0.030 | 0.0734 | 0 | 0.1034 | yes |  |
| ireland_5g:driving | after_stall | 26 | 0.0385 | 0.030 | 1.0000 | 0 | 1.0300 | yes |  |
| ireland_5g:driving | low_buffer | 20 | 0.0500 | 0.030 | 1.3000 | 0 | 1.3300 | yes |  |
| norway_3g:ferry | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -1.268 |
| norway_3g:ferry | low_level | 176 | 0.0227 | 0.030 | 0.1477 | 0 | 0.1777 | yes |  |
| norway_3g:ferry | volatile | 92 | 0.0326 | 0.030 | 0.2826 | 0 | 0.3126 | yes |  |
| norway_3g:ferry | after_stall | 9 | 0.3333 | 0.030 | 2.8889 | 0 | 2.9189 | yes |  |
| norway_3g:ferry | low_buffer | 11 | 0.2727 | 0.030 | 2.3636 | 0 | 2.3936 | yes |  |
| norway_3g:metro | global | 368 | 0.0435 | 0.030 | 0.1413 | 0 | 0.1713 | yes | -4.741 |
| norway_3g:metro | low_level | 139 | 0.1007 | 0.030 | 0.1871 | 0 | 0.2171 | yes |  |
| norway_3g:metro | volatile | 32 | 0.2500 | 0.030 | 0.8125 | 0 | 0.8425 | yes |  |
| norway_3g:metro | after_stall | 17 | 0.7647 | 0.030 | 1.5294 | 0 | 1.5594 | yes |  |
| norway_3g:metro | low_buffer | 18 | 0.7778 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| norway_3g:car | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes | 0.171 |
| norway_3g:car | low_level | 2 | 0.0000 | 0.030 | 13.0000 | 0 | 13.0300 | yes |  |
| all scenarios, one client | global | 3358 | 0.0131 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.912 |
| all scenarios, one client | low_level | 487 | 0.0534 | 0.030 | 0.0534 | 0 | 0.0834 | yes |  |
| all scenarios, one client | volatile | 946 | 0.0285 | 0.030 | 0.0275 | 0 | 0.0575 | yes |  |
| all scenarios, one client | after_stall | 83 | 0.2771 | 0.030 | 0.3133 | 0 | 0.3433 | yes |  |
| all scenarios, one client | low_buffer | 74 | 0.3378 | 0.030 | 0.3514 | 0 | 0.3814 | yes |  |

## Stall budget streams of ml_e2#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.412 |
| belgium_4g:car | volatile | 9 | 0.0000 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes | 14.406 |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.030 | 1.0833 | 0 | 1.1133 | yes |  |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.067 |
| belgium_4g:tram | volatile | 10 | 0.0000 | 0.030 | 1.3000 | 0 | 1.3300 | yes |  |
| ireland_5g:static | global | 552 | 0.0036 | 0.030 | 0.0942 | 0 | 0.1242 | yes | 13.874 |
| ireland_5g:static | volatile | 344 | 0.0029 | 0.030 | 0.0378 | 0 | 0.0678 | yes |  |
| ireland_5g:static | after_stall | 5 | 0.2000 | 0.030 | 2.6000 | 0 | 2.6300 | yes |  |
| ireland_5g:static | low_buffer | 3 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |  |
| norway_3g:bus | global | 276 | 0.0036 | 0.030 | 0.1884 | 0 | 0.2184 | yes | 0.110 |
| norway_3g:bus | low_level | 24 | 0.0000 | 0.030 | 0.5417 | 0 | 0.5717 | yes |  |
| norway_3g:bus | volatile | 25 | 0.0400 | 0.030 | 0.5200 | 0 | 0.5500 | yes |  |
| norway_3g:bus | after_stall | 3 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |  |
| norway_3g:bus | low_buffer | 2 | 0.5000 | 0.030 | 6.5000 | 0 | 6.5300 | yes |  |
| norway_3g:train | global | 322 | 0.0280 | 0.030 | 0.1615 | 0 | 0.1915 | yes | -1.286 |
| norway_3g:train | low_level | 163 | 0.0491 | 0.030 | 0.0798 | 0 | 0.1098 | yes |  |
| norway_3g:train | volatile | 65 | 0.0769 | 0.030 | 0.2000 | 0 | 0.2300 | yes |  |
| norway_3g:train | after_stall | 22 | 0.1818 | 0.030 | 0.5909 | 0 | 0.6209 | yes |  |
| norway_3g:train | low_buffer | 19 | 0.2632 | 0.030 | 0.6842 | 0 | 0.7142 | yes |  |
| ireland_5g:driving | global | 782 | 0.0128 | 0.030 | 0.0665 | 0 | 0.0965 | yes | 6.478 |
| ireland_5g:driving | volatile | 354 | 0.0141 | 0.030 | 0.0367 | 0 | 0.0667 | yes |  |
| ireland_5g:driving | after_stall | 26 | 0.0385 | 0.030 | 0.5000 | 0 | 0.5300 | yes |  |
| ireland_5g:driving | low_buffer | 20 | 0.0500 | 0.030 | 0.6500 | 0 | 0.6800 | yes |  |
| norway_3g:ferry | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -1.268 |
| norway_3g:ferry | low_level | 176 | 0.0227 | 0.030 | 0.0739 | 0 | 0.1039 | yes |  |
| norway_3g:ferry | volatile | 92 | 0.0326 | 0.030 | 0.1413 | 0 | 0.1713 | yes |  |
| norway_3g:ferry | after_stall | 9 | 0.3333 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| norway_3g:ferry | low_buffer | 11 | 0.2727 | 0.030 | 1.1818 | 0 | 1.2118 | yes |  |
| norway_3g:metro | global | 368 | 0.0435 | 0.030 | 0.1413 | 0 | 0.1713 | yes | -4.615 |
| norway_3g:metro | low_level | 145 | 0.0966 | 0.030 | 0.0897 | 0 | 0.1197 | yes |  |
| norway_3g:metro | volatile | 36 | 0.3056 | 0.030 | 0.3611 | 0 | 0.3911 | yes |  |
| norway_3g:metro | after_stall | 17 | 0.7647 | 0.030 | 0.7647 | 0 | 0.7947 | yes |  |
| norway_3g:metro | low_buffer | 18 | 0.7778 | 0.030 | 0.7222 | 1 | 0.8078 | yes |  |
| norway_3g:car | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes | 0.171 |
| norway_3g:car | low_level | 2 | 0.0000 | 0.030 | 6.5000 | 0 | 6.5300 | yes |  |
| all scenarios, one client | global | 3358 | 0.0128 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.885 |
| all scenarios, one client | low_level | 502 | 0.0518 | 0.030 | 0.0259 | 3 | 0.0619 | yes |  |
| all scenarios, one client | volatile | 946 | 0.0275 | 0.030 | 0.0137 | 0 | 0.0437 | yes |  |
| all scenarios, one client | after_stall | 82 | 0.2683 | 0.030 | 0.1585 | 7 | 0.2739 | yes |  |
| all scenarios, one client | low_buffer | 73 | 0.3288 | 0.030 | 0.1781 | 10 | 0.3451 | yes |  |

## Stall budget streams of x15_e2#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.905 |
| belgium_4g:car | volatile | 10 | 0.0000 | 0.030 | 1.3000 | 0 | 1.3300 | yes |  |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes | 14.572 |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.030 | 1.0833 | 0 | 1.1133 | yes |  |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.668 |
| belgium_4g:tram | volatile | 9 | 0.0000 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| ireland_5g:static | global | 552 | 0.0054 | 0.030 | 0.0942 | 0 | 0.1242 | yes | 14.365 |
| ireland_5g:static | volatile | 351 | 0.0057 | 0.030 | 0.0370 | 0 | 0.0670 | yes |  |
| ireland_5g:static | after_stall | 8 | 0.1250 | 0.030 | 1.6250 | 0 | 1.6550 | yes |  |
| ireland_5g:static | low_buffer | 11 | 0.1818 | 0.030 | 1.1818 | 0 | 1.2118 | yes |  |
| norway_3g:bus | global | 276 | 0.0181 | 0.030 | 0.1884 | 0 | 0.2184 | yes | -0.021 |
| norway_3g:bus | low_level | 25 | 0.0000 | 0.030 | 0.5200 | 0 | 0.5500 | yes |  |
| norway_3g:bus | volatile | 24 | 0.0833 | 0.030 | 0.5417 | 0 | 0.5717 | yes |  |
| norway_3g:bus | after_stall | 12 | 0.0833 | 0.030 | 1.0833 | 0 | 1.1133 | yes |  |
| norway_3g:bus | low_buffer | 10 | 0.2000 | 0.030 | 1.3000 | 0 | 1.3300 | yes |  |
| norway_3g:train | global | 322 | 0.0373 | 0.030 | 0.1615 | 0 | 0.1915 | yes | -2.773 |
| norway_3g:train | low_level | 147 | 0.0408 | 0.030 | 0.0884 | 0 | 0.1184 | yes |  |
| norway_3g:train | volatile | 58 | 0.0862 | 0.030 | 0.2241 | 0 | 0.2541 | yes |  |
| norway_3g:train | after_stall | 29 | 0.1379 | 0.030 | 0.4483 | 0 | 0.4783 | yes |  |
| norway_3g:train | low_buffer | 26 | 0.1538 | 0.030 | 0.5000 | 0 | 0.5300 | yes |  |
| ireland_5g:driving | global | 782 | 0.0473 | 0.030 | 0.0665 | 0 | 0.0965 | yes | 5.882 |
| ireland_5g:driving | volatile | 321 | 0.0249 | 0.030 | 0.0405 | 0 | 0.0705 | yes |  |
| ireland_5g:driving | after_stall | 98 | 0.0714 | 0.030 | 0.1327 | 0 | 0.1627 | yes |  |
| ireland_5g:driving | low_buffer | 84 | 0.1190 | 0.030 | 0.1548 | 0 | 0.1848 | yes |  |
| norway_3g:ferry | global | 552 | 0.0181 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -1.273 |
| norway_3g:ferry | low_level | 165 | 0.0485 | 0.030 | 0.0788 | 0 | 0.1088 | yes |  |
| norway_3g:ferry | volatile | 76 | 0.0658 | 0.030 | 0.1711 | 0 | 0.2011 | yes |  |
| norway_3g:ferry | after_stall | 22 | 0.1818 | 0.030 | 0.5909 | 0 | 0.6209 | yes |  |
| norway_3g:ferry | low_buffer | 24 | 0.1667 | 0.030 | 0.5417 | 0 | 0.5717 | yes |  |
| norway_3g:metro | global | 368 | 0.0489 | 0.030 | 0.1413 | 0 | 0.1713 | yes | -4.953 |
| norway_3g:metro | low_level | 143 | 0.0979 | 0.030 | 0.0909 | 0 | 0.1209 | yes |  |
| norway_3g:metro | volatile | 27 | 0.4074 | 0.030 | 0.4815 | 0 | 0.5115 | yes |  |
| norway_3g:metro | after_stall | 20 | 0.7500 | 0.030 | 0.6500 | 2 | 0.7800 | yes |  |
| norway_3g:metro | low_buffer | 23 | 0.6522 | 0.030 | 0.5652 | 2 | 0.6822 | yes |  |
| norway_3g:car | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes | 0.453 |
| norway_3g:car | low_level | 1 | 0.0000 | 0.030 | 13.0000 | 0 | 13.0300 | yes |  |
| all scenarios, one client | global | 3358 | 0.0238 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.788 |
| all scenarios, one client | low_level | 469 | 0.0640 | 0.030 | 0.0277 | 7 | 0.0726 | yes |  |
| all scenarios, one client | volatile | 894 | 0.0391 | 0.030 | 0.0145 | 7 | 0.0524 | yes |  |
| all scenarios, one client | after_stall | 179 | 0.1564 | 0.030 | 0.0726 | 11 | 0.1641 | yes |  |
| all scenarios, one client | low_buffer | 165 | 0.1818 | 0.030 | 0.0788 | 13 | 0.1876 | yes |  |

## Stall budget streams of x20_e1#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.900 |
| belgium_4g:car | volatile | 11 | 0.0000 | 0.030 | 2.3636 | 0 | 2.3936 | yes |  |
| belgium_4g:car | low_buffer | 1 | 0.0000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |  |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes | 14.649 |
| belgium_4g:bus | volatile | 14 | 0.0000 | 0.030 | 1.8571 | 0 | 1.8871 | yes |  |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.679 |
| belgium_4g:tram | volatile | 12 | 0.0000 | 0.030 | 2.1667 | 0 | 2.1967 | yes |  |
| ireland_5g:static | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes | 14.451 |
| ireland_5g:static | volatile | 356 | 0.0084 | 0.030 | 0.0730 | 0 | 0.1030 | yes |  |
| ireland_5g:static | after_stall | 9 | 0.3333 | 0.030 | 2.8889 | 0 | 2.9189 | yes |  |
| ireland_5g:static | low_buffer | 13 | 0.3077 | 0.030 | 2.0000 | 0 | 2.0300 | yes |  |
| norway_3g:bus | global | 276 | 0.0942 | 0.030 | 0.1884 | 0 | 0.2184 | yes | -3.168 |
| norway_3g:bus | low_level | 29 | 0.0000 | 0.030 | 0.8966 | 0 | 0.9266 | yes |  |
| norway_3g:bus | volatile | 21 | 0.0476 | 0.030 | 1.2381 | 0 | 1.2681 | yes |  |
| norway_3g:bus | after_stall | 64 | 0.1406 | 0.030 | 0.4062 | 0 | 0.4363 | yes |  |
| norway_3g:bus | low_buffer | 70 | 0.2286 | 0.030 | 0.3714 | 0 | 0.4014 | yes |  |
| norway_3g:train | global | 322 | 0.0994 | 0.030 | 0.1615 | 0 | 0.1915 | yes | -3.411 |
| norway_3g:train | low_level | 142 | 0.1268 | 0.030 | 0.1831 | 0 | 0.2131 | yes |  |
| norway_3g:train | volatile | 46 | 0.1522 | 0.030 | 0.5652 | 0 | 0.5952 | yes |  |
| norway_3g:train | after_stall | 64 | 0.2031 | 0.030 | 0.4062 | 0 | 0.4363 | yes |  |
| norway_3g:train | low_buffer | 71 | 0.2254 | 0.030 | 0.3662 | 0 | 0.3962 | yes |  |
| ireland_5g:driving | global | 782 | 0.0601 | 0.030 | 0.0665 | 0 | 0.0965 | yes | 5.421 |
| ireland_5g:driving | volatile | 330 | 0.0273 | 0.030 | 0.0788 | 0 | 0.1088 | yes |  |
| ireland_5g:driving | after_stall | 114 | 0.1491 | 0.030 | 0.2281 | 0 | 0.2581 | yes |  |
| ireland_5g:driving | low_buffer | 107 | 0.1776 | 0.030 | 0.2430 | 0 | 0.2730 | yes |  |
| norway_3g:ferry | global | 552 | 0.0707 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -2.313 |
| norway_3g:ferry | low_level | 151 | 0.0530 | 0.030 | 0.1722 | 0 | 0.2022 | yes |  |
| norway_3g:ferry | volatile | 62 | 0.0968 | 0.030 | 0.4194 | 0 | 0.4494 | yes |  |
| norway_3g:ferry | after_stall | 87 | 0.1609 | 0.030 | 0.2989 | 0 | 0.3289 | yes |  |
| norway_3g:ferry | low_buffer | 101 | 0.1980 | 0.030 | 0.2574 | 0 | 0.2874 | yes |  |
| norway_3g:metro | global | 368 | 0.0598 | 0.030 | 0.1413 | 0 | 0.1713 | yes | -4.560 |
| norway_3g:metro | low_level | 110 | 0.1364 | 0.030 | 0.2364 | 0 | 0.2664 | yes |  |
| norway_3g:metro | volatile | 26 | 0.3462 | 0.030 | 1.0000 | 0 | 1.0300 | yes |  |
| norway_3g:metro | after_stall | 26 | 0.6538 | 0.030 | 1.0000 | 0 | 1.0300 | yes |  |
| norway_3g:metro | low_buffer | 50 | 0.3600 | 0.030 | 0.5200 | 0 | 0.5500 | yes |  |
| norway_3g:car | global | 46 | 0.0217 | 0.030 | 1.1304 | 0 | 1.1604 | yes | -0.407 |
| norway_3g:car | after_stall | 3 | 0.0000 | 0.030 | 8.6667 | 0 | 8.6967 | yes |  |
| norway_3g:car | low_buffer | 2 | 0.5000 | 0.030 | 13.0000 | 0 | 13.0300 | yes |  |
| all scenarios, one client | global | 3358 | 0.0307 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.446 |
| all scenarios, one client | low_level | 468 | 0.0769 | 0.030 | 0.0556 | 0 | 0.0856 | yes |  |
| all scenarios, one client | volatile | 926 | 0.0335 | 0.030 | 0.0281 | 0 | 0.0581 | yes |  |
| all scenarios, one client | after_stall | 231 | 0.1645 | 0.030 | 0.1126 | 6 | 0.1685 | yes |  |
| all scenarios, one client | low_buffer | 234 | 0.1880 | 0.030 | 0.1111 | 12 | 0.1924 | yes |  |

## Stall budget streams of x20_e2#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.900 |
| belgium_4g:car | volatile | 11 | 0.0000 | 0.030 | 1.1818 | 0 | 1.2118 | yes |  |
| belgium_4g:car | low_buffer | 1 | 0.0000 | 0.030 | 13.0000 | 0 | 13.0300 | yes |  |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes | 14.649 |
| belgium_4g:bus | volatile | 14 | 0.0000 | 0.030 | 0.9286 | 0 | 0.9586 | yes |  |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.679 |
| belgium_4g:tram | volatile | 12 | 0.0000 | 0.030 | 1.0833 | 0 | 1.1133 | yes |  |
| ireland_5g:static | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes | 14.420 |
| ireland_5g:static | volatile | 357 | 0.0084 | 0.030 | 0.0364 | 0 | 0.0664 | yes |  |
| ireland_5g:static | after_stall | 9 | 0.3333 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| ireland_5g:static | low_buffer | 13 | 0.3077 | 0.030 | 1.0000 | 0 | 1.0300 | yes |  |
| norway_3g:bus | global | 276 | 0.0725 | 0.030 | 0.1884 | 0 | 0.2184 | yes | -2.562 |
| norway_3g:bus | low_level | 28 | 0.0000 | 0.030 | 0.4643 | 0 | 0.4943 | yes |  |
| norway_3g:bus | volatile | 26 | 0.0769 | 0.030 | 0.5000 | 0 | 0.5300 | yes |  |
| norway_3g:bus | after_stall | 46 | 0.1739 | 0.030 | 0.2826 | 0 | 0.3126 | yes |  |
| norway_3g:bus | low_buffer | 50 | 0.2000 | 0.030 | 0.2600 | 0 | 0.2900 | yes |  |
| norway_3g:train | global | 322 | 0.0870 | 0.030 | 0.1615 | 0 | 0.1915 | yes | -3.683 |
| norway_3g:train | low_level | 150 | 0.1000 | 0.030 | 0.0867 | 0 | 0.1167 | yes |  |
| norway_3g:train | volatile | 45 | 0.2000 | 0.030 | 0.2889 | 0 | 0.3189 | yes |  |
| norway_3g:train | after_stall | 56 | 0.2321 | 0.030 | 0.2321 | 0 | 0.2621 | yes |  |
| norway_3g:train | low_buffer | 52 | 0.2500 | 0.030 | 0.2500 | 0 | 0.2800 | yes |  |
| ireland_5g:driving | global | 782 | 0.0563 | 0.030 | 0.0665 | 0 | 0.0965 | yes | 5.134 |
| ireland_5g:driving | volatile | 325 | 0.0246 | 0.030 | 0.0400 | 0 | 0.0700 | yes |  |
| ireland_5g:driving | after_stall | 113 | 0.0885 | 0.030 | 0.1150 | 0 | 0.1450 | yes |  |
| ireland_5g:driving | low_buffer | 100 | 0.1100 | 0.030 | 0.1300 | 0 | 0.1600 | yes |  |
| norway_3g:ferry | global | 552 | 0.0598 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -1.968 |
| norway_3g:ferry | low_level | 152 | 0.0592 | 0.030 | 0.0855 | 0 | 0.1155 | yes |  |
| norway_3g:ferry | volatile | 61 | 0.0820 | 0.030 | 0.2131 | 0 | 0.2431 | yes |  |
| norway_3g:ferry | after_stall | 75 | 0.1200 | 0.030 | 0.1733 | 0 | 0.2033 | yes |  |
| norway_3g:ferry | low_buffer | 94 | 0.1383 | 0.030 | 0.1383 | 0 | 0.1683 | yes |  |
| norway_3g:metro | global | 368 | 0.0652 | 0.030 | 0.1413 | 0 | 0.1713 | yes | -5.796 |
| norway_3g:metro | low_level | 120 | 0.1250 | 0.030 | 0.1083 | 1 | 0.1467 | yes |  |
| norway_3g:metro | volatile | 35 | 0.3714 | 0.030 | 0.3714 | 0 | 0.4014 | yes |  |
| norway_3g:metro | after_stall | 30 | 0.6000 | 0.030 | 0.4333 | 5 | 0.6300 | yes |  |
| norway_3g:metro | low_buffer | 41 | 0.4390 | 0.030 | 0.3171 | 5 | 0.4690 | yes |  |
| norway_3g:car | global | 46 | 0.0217 | 0.030 | 1.1304 | 0 | 1.1604 | yes | -0.407 |
| norway_3g:car | after_stall | 3 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |  |
| norway_3g:car | low_buffer | 2 | 0.5000 | 0.030 | 6.5000 | 0 | 6.5300 | yes |  |
| all scenarios, one client | global | 3358 | 0.0307 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.358 |
| all scenarios, one client | low_level | 479 | 0.0731 | 0.030 | 0.0271 | 12 | 0.0822 | yes |  |
| all scenarios, one client | volatile | 908 | 0.0330 | 0.030 | 0.0143 | 1 | 0.0454 | yes |  |
| all scenarios, one client | after_stall | 228 | 0.1623 | 0.030 | 0.0570 | 19 | 0.1704 | yes |  |
| all scenarios, one client | low_buffer | 212 | 0.1840 | 0.030 | 0.0613 | 22 | 0.1951 | yes |  |

## Stall budget streams of x20_glob#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.900 |
| belgium_4g:car | volatile | 11 | 0.0000 | 0.030 | 4.7273 | 0 | 4.7573 | yes |  |
| belgium_4g:car | low_buffer | 1 | 0.0000 | 0.030 | 52.0000 | 0 | 52.0300 | yes |  |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes | 14.649 |
| belgium_4g:bus | volatile | 14 | 0.0000 | 0.030 | 3.7143 | 0 | 3.7443 | yes |  |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.679 |
| belgium_4g:tram | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |  |
| ireland_5g:static | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes | 14.451 |
| ireland_5g:static | volatile | 356 | 0.0084 | 0.030 | 0.1461 | 0 | 0.1761 | yes |  |
| ireland_5g:static | after_stall | 9 | 0.3333 | 0.030 | 5.7778 | 0 | 5.8078 | yes |  |
| ireland_5g:static | low_buffer | 13 | 0.3077 | 0.030 | 4.0000 | 0 | 4.0300 | yes |  |
| norway_3g:bus | global | 276 | 0.1123 | 0.030 | 0.1884 | 0 | 0.2184 | yes | -3.804 |
| norway_3g:bus | low_level | 33 | 0.0303 | 0.030 | 1.5758 | 0 | 1.6058 | yes |  |
| norway_3g:bus | volatile | 21 | 0.0476 | 0.030 | 2.4762 | 0 | 2.5062 | yes |  |
| norway_3g:bus | after_stall | 69 | 0.2029 | 0.030 | 0.7536 | 0 | 0.7836 | yes |  |
| norway_3g:bus | low_buffer | 73 | 0.2877 | 0.030 | 0.7123 | 0 | 0.7423 | yes |  |
| norway_3g:train | global | 322 | 0.0994 | 0.030 | 0.1615 | 0 | 0.1915 | yes | -3.615 |
| norway_3g:train | low_level | 142 | 0.1268 | 0.030 | 0.3662 | 0 | 0.3962 | yes |  |
| norway_3g:train | volatile | 45 | 0.1556 | 0.030 | 1.1556 | 0 | 1.1856 | yes |  |
| norway_3g:train | after_stall | 64 | 0.2031 | 0.030 | 0.8125 | 0 | 0.8425 | yes |  |
| norway_3g:train | low_buffer | 75 | 0.2133 | 0.030 | 0.6933 | 0 | 0.7233 | yes |  |
| ireland_5g:driving | global | 782 | 0.0639 | 0.030 | 0.0665 | 0 | 0.0965 | yes | 5.646 |
| ireland_5g:driving | volatile | 336 | 0.0238 | 0.030 | 0.1548 | 0 | 0.1848 | yes |  |
| ireland_5g:driving | after_stall | 104 | 0.2115 | 0.030 | 0.5000 | 0 | 0.5300 | yes |  |
| ireland_5g:driving | low_buffer | 106 | 0.3019 | 0.030 | 0.4906 | 0 | 0.5206 | yes |  |
| norway_3g:ferry | global | 552 | 0.0815 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -2.419 |
| norway_3g:ferry | low_level | 146 | 0.0616 | 0.030 | 0.3562 | 0 | 0.3862 | yes |  |
| norway_3g:ferry | volatile | 64 | 0.0938 | 0.030 | 0.8125 | 0 | 0.8425 | yes |  |
| norway_3g:ferry | after_stall | 94 | 0.1915 | 0.030 | 0.5532 | 0 | 0.5832 | yes |  |
| norway_3g:ferry | low_buffer | 122 | 0.2295 | 0.030 | 0.4262 | 0 | 0.4562 | yes |  |
| norway_3g:metro | global | 368 | 0.0707 | 0.030 | 0.1413 | 0 | 0.1713 | yes | -5.589 |
| norway_3g:metro | low_level | 113 | 0.1327 | 0.030 | 0.4602 | 0 | 0.4902 | yes |  |
| norway_3g:metro | volatile | 30 | 0.4000 | 0.030 | 1.7333 | 0 | 1.7633 | yes |  |
| norway_3g:metro | after_stall | 37 | 0.4595 | 0.030 | 1.4054 | 0 | 1.4354 | yes |  |
| norway_3g:metro | low_buffer | 55 | 0.4000 | 0.030 | 0.9455 | 0 | 0.9755 | yes |  |
| norway_3g:car | global | 46 | 0.0217 | 0.030 | 1.1304 | 0 | 1.1604 | yes | -0.407 |
| norway_3g:car | after_stall | 3 | 0.0000 | 0.030 | 17.3333 | 0 | 17.3633 | yes |  |
| norway_3g:car | low_buffer | 2 | 0.5000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |  |
| all scenarios, one client | global | 3358 | 0.0319 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.522 |
| all scenarios, one client | low_level | 463 | 0.0734 | 0.030 | 0.1123 | 0 | 0.1423 | yes |  |
| all scenarios, one client | volatile | 911 | 0.0307 | 0.030 | 0.0571 | 0 | 0.0871 | yes |  |
| all scenarios, one client | after_stall | 229 | 0.1878 | 0.030 | 0.2271 | 0 | 0.2571 | yes |  |
| all scenarios, one client | low_buffer | 262 | 0.2137 | 0.030 | 0.1985 | 0 | 0.2285 | yes |  |

## Stall budget streams of x20_fixed#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.900 |
| belgium_4g:car | volatile | 11 | 0.0000 | 0.030 | 4.7273 | 0 | 4.7573 | yes |  |
| belgium_4g:car | low_buffer | 1 | 0.0000 | 0.030 | 52.0000 | 0 | 52.0300 | yes |  |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes | 14.649 |
| belgium_4g:bus | volatile | 14 | 0.0000 | 0.030 | 3.7143 | 0 | 3.7443 | yes |  |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.679 |
| belgium_4g:tram | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |  |
| ireland_5g:static | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes | 14.451 |
| ireland_5g:static | volatile | 356 | 0.0084 | 0.030 | 0.1461 | 0 | 0.1761 | yes |  |
| ireland_5g:static | after_stall | 9 | 0.3333 | 0.030 | 5.7778 | 0 | 5.8078 | yes |  |
| ireland_5g:static | low_buffer | 13 | 0.3077 | 0.030 | 4.0000 | 0 | 4.0300 | yes |  |
| norway_3g:bus | global | 276 | 0.1123 | 0.030 | 0.1884 | 0 | 0.2184 | yes | -3.804 |
| norway_3g:bus | low_level | 33 | 0.0303 | 0.030 | 1.5758 | 0 | 1.6058 | yes |  |
| norway_3g:bus | volatile | 21 | 0.0476 | 0.030 | 2.4762 | 0 | 2.5062 | yes |  |
| norway_3g:bus | after_stall | 69 | 0.2029 | 0.030 | 0.7536 | 0 | 0.7836 | yes |  |
| norway_3g:bus | low_buffer | 73 | 0.2877 | 0.030 | 0.7123 | 0 | 0.7423 | yes |  |
| norway_3g:train | global | 322 | 0.1149 | 0.030 | 0.1615 | 0 | 0.1915 | yes | -3.747 |
| norway_3g:train | low_level | 142 | 0.1268 | 0.030 | 0.3662 | 0 | 0.3962 | yes |  |
| norway_3g:train | volatile | 45 | 0.1556 | 0.030 | 1.1556 | 0 | 1.1856 | yes |  |
| norway_3g:train | after_stall | 69 | 0.2609 | 0.030 | 0.7536 | 0 | 0.7836 | yes |  |
| norway_3g:train | low_buffer | 79 | 0.2658 | 0.030 | 0.6582 | 0 | 0.6882 | yes |  |
| ireland_5g:driving | global | 782 | 0.1905 | 0.030 | 0.0665 | 0 | 0.0965 | NO | 0.505 |
| ireland_5g:driving | volatile | 349 | 0.0888 | 0.030 | 0.1490 | 0 | 0.1790 | yes |  |
| ireland_5g:driving | after_stall | 250 | 0.4160 | 0.030 | 0.2080 | 0 | 0.2380 | NO |  |
| ireland_5g:driving | low_buffer | 251 | 0.4781 | 0.030 | 0.2072 | 0 | 0.2372 | NO |  |
| norway_3g:ferry | global | 552 | 0.1486 | 0.030 | 0.0942 | 0 | 0.1242 | NO | -3.419 |
| norway_3g:ferry | low_level | 146 | 0.0616 | 0.030 | 0.3562 | 0 | 0.3862 | yes |  |
| norway_3g:ferry | volatile | 63 | 0.0952 | 0.030 | 0.8254 | 0 | 0.8554 | yes |  |
| norway_3g:ferry | after_stall | 131 | 0.3893 | 0.030 | 0.3969 | 0 | 0.4269 | yes |  |
| norway_3g:ferry | low_buffer | 158 | 0.3987 | 0.030 | 0.3291 | 0 | 0.3591 | NO |  |
| norway_3g:metro | global | 368 | 0.0707 | 0.030 | 0.1413 | 0 | 0.1713 | yes | -5.589 |
| norway_3g:metro | low_level | 113 | 0.1327 | 0.030 | 0.4602 | 0 | 0.4902 | yes |  |
| norway_3g:metro | volatile | 30 | 0.4000 | 0.030 | 1.7333 | 0 | 1.7633 | yes |  |
| norway_3g:metro | after_stall | 37 | 0.4595 | 0.030 | 1.4054 | 0 | 1.4354 | yes |  |
| norway_3g:metro | low_buffer | 55 | 0.4000 | 0.030 | 0.9455 | 0 | 0.9755 | yes |  |
| norway_3g:car | global | 46 | 0.0217 | 0.030 | 1.1304 | 0 | 1.1604 | yes | -0.407 |
| norway_3g:car | after_stall | 3 | 0.0000 | 0.030 | 17.3333 | 0 | 17.3633 | yes |  |
| norway_3g:car | low_buffer | 2 | 0.5000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |  |
| all scenarios, one client | global | 3358 | 0.0986 | 0.030 | 0.0155 | 0 | 0.0455 | NO | 2.659 |
| all scenarios, one client | low_level | 434 | 0.0991 | 0.030 | 0.1198 | 0 | 0.1498 | yes |  |
| all scenarios, one client | volatile | 901 | 0.0666 | 0.030 | 0.0577 | 0 | 0.0877 | yes |  |
| all scenarios, one client | after_stall | 568 | 0.3644 | 0.030 | 0.0915 | 0 | 0.1215 | NO |  |
| all scenarios, one client | low_buffer | 632 | 0.3987 | 0.030 | 0.0823 | 0 | 0.1123 | NO |  |
