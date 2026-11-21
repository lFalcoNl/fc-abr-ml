# Development run d3 (VALIDATION windows only)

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
| x15_reg#0 | 14.905 | 14.572 | 14.668 | 14.365 | -0.021 | -2.773 | 5.636 | -1.273 | -4.477 | 0.453 | 4.726 |
| x15_glob#0 | 14.905 | 14.572 | 14.668 | 14.365 | -0.021 | -2.773 | 5.636 | -1.273 | -4.477 | 0.453 | 4.726 |
| x15_fixed#0 | 14.905 | 14.572 | 14.668 | 14.365 | -0.021 | -2.773 | 5.636 | -1.273 | -4.477 | 0.453 | 4.726 |
| x20_reg#0 | 14.900 | 14.649 | 14.679 | 14.451 | -3.804 | -3.747 | 0.611 | -3.419 | -5.589 | -0.407 | 2.684 |
| x20_glob#0 | 14.900 | 14.649 | 14.679 | 14.451 | -3.804 | -3.747 | 0.611 | -3.419 | -5.589 | -0.407 | 2.684 |
| x20_fixed#0 | 14.900 | 14.649 | 14.679 | 14.451 | -3.804 | -3.747 | 0.505 | -3.419 | -5.589 | -0.407 | 2.659 |
| a01_reg#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |
| a05_reg#0 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 | 4.926 |

ml#0: beats the best competitor in 8/10 scenarios
x15_reg#0: beats the best competitor in 8/10 scenarios
x15_glob#0: beats the best competitor in 8/10 scenarios
x15_fixed#0: beats the best competitor in 8/10 scenarios
x20_reg#0: beats the best competitor in 4/10 scenarios
x20_glob#0: beats the best competitor in 4/10 scenarios
x20_fixed#0: beats the best competitor in 4/10 scenarios
a01_reg#0: beats the best competitor in 8/10 scenarios
a05_reg#0: beats the best competitor in 8/10 scenarios

## Stall budget streams of ml#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds |
|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:car | volatile | 9 | 0.0000 | 0.030 | 5.7778 | 0 | 5.8078 | yes |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:tram | volatile | 10 | 0.0000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |
| ireland_5g:static | global | 552 | 0.0036 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| ireland_5g:static | volatile | 344 | 0.0029 | 0.030 | 0.1512 | 0 | 0.1812 | yes |
| ireland_5g:static | after_stall | 5 | 0.2000 | 0.030 | 10.4000 | 0 | 10.4300 | yes |
| ireland_5g:static | low_buffer | 3 | 0.0000 | 0.030 | 17.3333 | 0 | 17.3633 | yes |
| norway_3g:bus | global | 276 | 0.0036 | 0.030 | 0.1884 | 0 | 0.2184 | yes |
| norway_3g:bus | low_level | 24 | 0.0000 | 0.030 | 2.1667 | 0 | 2.1967 | yes |
| norway_3g:bus | volatile | 25 | 0.0400 | 0.030 | 2.0800 | 0 | 2.1100 | yes |
| norway_3g:bus | after_stall | 3 | 0.0000 | 0.030 | 17.3333 | 0 | 17.3633 | yes |
| norway_3g:bus | low_buffer | 2 | 0.5000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |
| norway_3g:train | global | 322 | 0.0280 | 0.030 | 0.1615 | 0 | 0.1915 | yes |
| norway_3g:train | low_level | 163 | 0.0491 | 0.030 | 0.3190 | 0 | 0.3490 | yes |
| norway_3g:train | volatile | 65 | 0.0769 | 0.030 | 0.8000 | 0 | 0.8300 | yes |
| norway_3g:train | after_stall | 22 | 0.1818 | 0.030 | 2.3636 | 0 | 2.3936 | yes |
| norway_3g:train | low_buffer | 19 | 0.2632 | 0.030 | 2.7368 | 0 | 2.7668 | yes |
| ireland_5g:driving | global | 782 | 0.0128 | 0.030 | 0.0665 | 0 | 0.0965 | yes |
| ireland_5g:driving | volatile | 354 | 0.0141 | 0.030 | 0.1469 | 0 | 0.1769 | yes |
| ireland_5g:driving | after_stall | 26 | 0.0385 | 0.030 | 2.0000 | 0 | 2.0300 | yes |
| ireland_5g:driving | low_buffer | 20 | 0.0500 | 0.030 | 2.6000 | 0 | 2.6300 | yes |
| norway_3g:ferry | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| norway_3g:ferry | low_level | 176 | 0.0227 | 0.030 | 0.2955 | 0 | 0.3255 | yes |
| norway_3g:ferry | volatile | 92 | 0.0326 | 0.030 | 0.5652 | 0 | 0.5952 | yes |
| norway_3g:ferry | after_stall | 9 | 0.3333 | 0.030 | 5.7778 | 0 | 5.8078 | yes |
| norway_3g:ferry | low_buffer | 11 | 0.2727 | 0.030 | 4.7273 | 0 | 4.7573 | yes |
| norway_3g:metro | global | 368 | 0.0435 | 0.030 | 0.1413 | 0 | 0.1713 | yes |
| norway_3g:metro | low_level | 139 | 0.1007 | 0.030 | 0.3741 | 0 | 0.4041 | yes |
| norway_3g:metro | volatile | 30 | 0.2667 | 0.030 | 1.7333 | 0 | 1.7633 | yes |
| norway_3g:metro | after_stall | 17 | 0.7647 | 0.030 | 3.0588 | 0 | 3.0888 | yes |
| norway_3g:metro | low_buffer | 17 | 0.8235 | 0.030 | 3.0588 | 0 | 3.0888 | yes |
| norway_3g:car | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes |
| norway_3g:car | low_level | 2 | 0.0000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |
| all scenarios, one client | global | 3358 | 0.0128 | 0.030 | 0.0155 | 0 | 0.0455 | yes |
| all scenarios, one client | low_level | 504 | 0.0516 | 0.030 | 0.1032 | 0 | 0.1332 | yes |
| all scenarios, one client | volatile | 941 | 0.0244 | 0.030 | 0.0553 | 0 | 0.0853 | yes |
| all scenarios, one client | after_stall | 82 | 0.2683 | 0.030 | 0.6341 | 0 | 0.6641 | yes |
| all scenarios, one client | low_buffer | 72 | 0.3333 | 0.030 | 0.7222 | 0 | 0.7522 | yes |

## Stall budget streams of x15_reg#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds |
|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:car | volatile | 10 | 0.0000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:tram | volatile | 9 | 0.0000 | 0.030 | 5.7778 | 0 | 5.8078 | yes |
| ireland_5g:static | global | 552 | 0.0054 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| ireland_5g:static | volatile | 351 | 0.0057 | 0.030 | 0.1481 | 0 | 0.1781 | yes |
| ireland_5g:static | after_stall | 8 | 0.1250 | 0.030 | 6.5000 | 0 | 6.5300 | yes |
| ireland_5g:static | low_buffer | 11 | 0.1818 | 0.030 | 4.7273 | 0 | 4.7573 | yes |
| norway_3g:bus | global | 276 | 0.0181 | 0.030 | 0.1884 | 0 | 0.2184 | yes |
| norway_3g:bus | low_level | 25 | 0.0000 | 0.030 | 2.0800 | 0 | 2.1100 | yes |
| norway_3g:bus | volatile | 24 | 0.0833 | 0.030 | 2.1667 | 0 | 2.1967 | yes |
| norway_3g:bus | after_stall | 12 | 0.0833 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| norway_3g:bus | low_buffer | 10 | 0.2000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |
| norway_3g:train | global | 322 | 0.0373 | 0.030 | 0.1615 | 0 | 0.1915 | yes |
| norway_3g:train | low_level | 147 | 0.0408 | 0.030 | 0.3537 | 0 | 0.3837 | yes |
| norway_3g:train | volatile | 58 | 0.0862 | 0.030 | 0.8966 | 0 | 0.9266 | yes |
| norway_3g:train | after_stall | 29 | 0.1379 | 0.030 | 1.7931 | 0 | 1.8231 | yes |
| norway_3g:train | low_buffer | 26 | 0.1538 | 0.030 | 2.0000 | 0 | 2.0300 | yes |
| ireland_5g:driving | global | 782 | 0.0550 | 0.030 | 0.0665 | 0 | 0.0965 | yes |
| ireland_5g:driving | volatile | 321 | 0.0280 | 0.030 | 0.1620 | 0 | 0.1920 | yes |
| ireland_5g:driving | after_stall | 97 | 0.1443 | 0.030 | 0.5361 | 0 | 0.5661 | yes |
| ireland_5g:driving | low_buffer | 97 | 0.2577 | 0.030 | 0.5361 | 0 | 0.5661 | yes |
| norway_3g:ferry | global | 552 | 0.0181 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| norway_3g:ferry | low_level | 165 | 0.0485 | 0.030 | 0.3152 | 0 | 0.3452 | yes |
| norway_3g:ferry | volatile | 76 | 0.0658 | 0.030 | 0.6842 | 0 | 0.7142 | yes |
| norway_3g:ferry | after_stall | 22 | 0.1818 | 0.030 | 2.3636 | 0 | 2.3936 | yes |
| norway_3g:ferry | low_buffer | 24 | 0.1667 | 0.030 | 2.1667 | 0 | 2.1967 | yes |
| norway_3g:metro | global | 368 | 0.0489 | 0.030 | 0.1413 | 0 | 0.1713 | yes |
| norway_3g:metro | low_level | 126 | 0.1111 | 0.030 | 0.4127 | 0 | 0.4427 | yes |
| norway_3g:metro | volatile | 27 | 0.4074 | 0.030 | 1.9259 | 0 | 1.9559 | yes |
| norway_3g:metro | after_stall | 20 | 0.7500 | 0.030 | 2.6000 | 0 | 2.6300 | yes |
| norway_3g:metro | low_buffer | 25 | 0.6000 | 0.030 | 2.0800 | 0 | 2.1100 | yes |
| norway_3g:car | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes |
| norway_3g:car | low_level | 1 | 0.0000 | 0.030 | 52.0000 | 0 | 52.0300 | yes |
| all scenarios, one client | global | 3358 | 0.0265 | 0.030 | 0.0155 | 0 | 0.0455 | yes |
| all scenarios, one client | low_level | 455 | 0.0615 | 0.030 | 0.1143 | 0 | 0.1443 | yes |
| all scenarios, one client | volatile | 897 | 0.0390 | 0.030 | 0.0580 | 0 | 0.0880 | yes |
| all scenarios, one client | after_stall | 186 | 0.1935 | 0.030 | 0.2796 | 0 | 0.3096 | yes |
| all scenarios, one client | low_buffer | 196 | 0.2500 | 0.030 | 0.2653 | 0 | 0.2953 | yes |

## Stall budget streams of x15_glob#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds |
|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:car | volatile | 10 | 0.0000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:tram | volatile | 9 | 0.0000 | 0.030 | 5.7778 | 0 | 5.8078 | yes |
| ireland_5g:static | global | 552 | 0.0054 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| ireland_5g:static | volatile | 351 | 0.0057 | 0.030 | 0.1481 | 0 | 0.1781 | yes |
| ireland_5g:static | after_stall | 8 | 0.1250 | 0.030 | 6.5000 | 0 | 6.5300 | yes |
| ireland_5g:static | low_buffer | 11 | 0.1818 | 0.030 | 4.7273 | 0 | 4.7573 | yes |
| norway_3g:bus | global | 276 | 0.0181 | 0.030 | 0.1884 | 0 | 0.2184 | yes |
| norway_3g:bus | low_level | 25 | 0.0000 | 0.030 | 2.0800 | 0 | 2.1100 | yes |
| norway_3g:bus | volatile | 24 | 0.0833 | 0.030 | 2.1667 | 0 | 2.1967 | yes |
| norway_3g:bus | after_stall | 12 | 0.0833 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| norway_3g:bus | low_buffer | 10 | 0.2000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |
| norway_3g:train | global | 322 | 0.0373 | 0.030 | 0.1615 | 0 | 0.1915 | yes |
| norway_3g:train | low_level | 147 | 0.0408 | 0.030 | 0.3537 | 0 | 0.3837 | yes |
| norway_3g:train | volatile | 58 | 0.0862 | 0.030 | 0.8966 | 0 | 0.9266 | yes |
| norway_3g:train | after_stall | 29 | 0.1379 | 0.030 | 1.7931 | 0 | 1.8231 | yes |
| norway_3g:train | low_buffer | 26 | 0.1538 | 0.030 | 2.0000 | 0 | 2.0300 | yes |
| ireland_5g:driving | global | 782 | 0.0563 | 0.030 | 0.0665 | 0 | 0.0965 | yes |
| ireland_5g:driving | volatile | 324 | 0.0278 | 0.030 | 0.1605 | 0 | 0.1905 | yes |
| ireland_5g:driving | after_stall | 98 | 0.1531 | 0.030 | 0.5306 | 0 | 0.5606 | yes |
| ireland_5g:driving | low_buffer | 98 | 0.2653 | 0.030 | 0.5306 | 0 | 0.5606 | yes |
| norway_3g:ferry | global | 552 | 0.0181 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| norway_3g:ferry | low_level | 165 | 0.0485 | 0.030 | 0.3152 | 0 | 0.3452 | yes |
| norway_3g:ferry | volatile | 76 | 0.0658 | 0.030 | 0.6842 | 0 | 0.7142 | yes |
| norway_3g:ferry | after_stall | 22 | 0.1818 | 0.030 | 2.3636 | 0 | 2.3936 | yes |
| norway_3g:ferry | low_buffer | 24 | 0.1667 | 0.030 | 2.1667 | 0 | 2.1967 | yes |
| norway_3g:metro | global | 368 | 0.0489 | 0.030 | 0.1413 | 0 | 0.1713 | yes |
| norway_3g:metro | low_level | 126 | 0.1111 | 0.030 | 0.4127 | 0 | 0.4427 | yes |
| norway_3g:metro | volatile | 27 | 0.4074 | 0.030 | 1.9259 | 0 | 1.9559 | yes |
| norway_3g:metro | after_stall | 20 | 0.7500 | 0.030 | 2.6000 | 0 | 2.6300 | yes |
| norway_3g:metro | low_buffer | 25 | 0.6000 | 0.030 | 2.0800 | 0 | 2.1100 | yes |
| norway_3g:car | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes |
| norway_3g:car | low_level | 1 | 0.0000 | 0.030 | 52.0000 | 0 | 52.0300 | yes |
| all scenarios, one client | global | 3358 | 0.0265 | 0.030 | 0.0155 | 0 | 0.0455 | yes |
| all scenarios, one client | low_level | 464 | 0.0603 | 0.030 | 0.1121 | 0 | 0.1421 | yes |
| all scenarios, one client | volatile | 904 | 0.0376 | 0.030 | 0.0575 | 0 | 0.0875 | yes |
| all scenarios, one client | after_stall | 181 | 0.2155 | 0.030 | 0.2873 | 0 | 0.3173 | yes |
| all scenarios, one client | low_buffer | 187 | 0.2727 | 0.030 | 0.2781 | 0 | 0.3081 | yes |

## Stall budget streams of x15_fixed#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds |
|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:car | volatile | 10 | 0.0000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:tram | volatile | 9 | 0.0000 | 0.030 | 5.7778 | 0 | 5.8078 | yes |
| ireland_5g:static | global | 552 | 0.0054 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| ireland_5g:static | volatile | 351 | 0.0057 | 0.030 | 0.1481 | 0 | 0.1781 | yes |
| ireland_5g:static | after_stall | 8 | 0.1250 | 0.030 | 6.5000 | 0 | 6.5300 | yes |
| ireland_5g:static | low_buffer | 11 | 0.1818 | 0.030 | 4.7273 | 0 | 4.7573 | yes |
| norway_3g:bus | global | 276 | 0.0181 | 0.030 | 0.1884 | 0 | 0.2184 | yes |
| norway_3g:bus | low_level | 25 | 0.0000 | 0.030 | 2.0800 | 0 | 2.1100 | yes |
| norway_3g:bus | volatile | 24 | 0.0833 | 0.030 | 2.1667 | 0 | 2.1967 | yes |
| norway_3g:bus | after_stall | 12 | 0.0833 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| norway_3g:bus | low_buffer | 10 | 0.2000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |
| norway_3g:train | global | 322 | 0.0373 | 0.030 | 0.1615 | 0 | 0.1915 | yes |
| norway_3g:train | low_level | 147 | 0.0408 | 0.030 | 0.3537 | 0 | 0.3837 | yes |
| norway_3g:train | volatile | 58 | 0.0862 | 0.030 | 0.8966 | 0 | 0.9266 | yes |
| norway_3g:train | after_stall | 29 | 0.1379 | 0.030 | 1.7931 | 0 | 1.8231 | yes |
| norway_3g:train | low_buffer | 26 | 0.1538 | 0.030 | 2.0000 | 0 | 2.0300 | yes |
| ireland_5g:driving | global | 782 | 0.0780 | 0.030 | 0.0665 | 0 | 0.0965 | yes |
| ireland_5g:driving | volatile | 331 | 0.0302 | 0.030 | 0.1571 | 0 | 0.1871 | yes |
| ireland_5g:driving | after_stall | 132 | 0.1894 | 0.030 | 0.3939 | 0 | 0.4239 | yes |
| ireland_5g:driving | low_buffer | 126 | 0.3333 | 0.030 | 0.4127 | 0 | 0.4427 | yes |
| norway_3g:ferry | global | 552 | 0.0181 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| norway_3g:ferry | low_level | 165 | 0.0485 | 0.030 | 0.3152 | 0 | 0.3452 | yes |
| norway_3g:ferry | volatile | 76 | 0.0658 | 0.030 | 0.6842 | 0 | 0.7142 | yes |
| norway_3g:ferry | after_stall | 22 | 0.1818 | 0.030 | 2.3636 | 0 | 2.3936 | yes |
| norway_3g:ferry | low_buffer | 24 | 0.1667 | 0.030 | 2.1667 | 0 | 2.1967 | yes |
| norway_3g:metro | global | 368 | 0.0489 | 0.030 | 0.1413 | 0 | 0.1713 | yes |
| norway_3g:metro | low_level | 126 | 0.1111 | 0.030 | 0.4127 | 0 | 0.4427 | yes |
| norway_3g:metro | volatile | 27 | 0.4074 | 0.030 | 1.9259 | 0 | 1.9559 | yes |
| norway_3g:metro | after_stall | 20 | 0.7500 | 0.030 | 2.6000 | 0 | 2.6300 | yes |
| norway_3g:metro | low_buffer | 25 | 0.6000 | 0.030 | 2.0800 | 0 | 2.1100 | yes |
| norway_3g:car | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes |
| norway_3g:car | low_level | 1 | 0.0000 | 0.030 | 52.0000 | 0 | 52.0300 | yes |
| all scenarios, one client | global | 3358 | 0.0325 | 0.030 | 0.0155 | 0 | 0.0455 | yes |
| all scenarios, one client | low_level | 464 | 0.0603 | 0.030 | 0.1121 | 0 | 0.1421 | yes |
| all scenarios, one client | volatile | 898 | 0.0390 | 0.030 | 0.0579 | 0 | 0.0879 | yes |
| all scenarios, one client | after_stall | 223 | 0.2242 | 0.030 | 0.2332 | 0 | 0.2632 | yes |
| all scenarios, one client | low_buffer | 222 | 0.3108 | 0.030 | 0.2342 | 0 | 0.2642 | NO |

## Stall budget streams of x20_reg#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds |
|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:car | volatile | 11 | 0.0000 | 0.030 | 4.7273 | 0 | 4.7573 | yes |
| belgium_4g:car | low_buffer | 1 | 0.0000 | 0.030 | 52.0000 | 0 | 52.0300 | yes |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes |
| belgium_4g:bus | volatile | 14 | 0.0000 | 0.030 | 3.7143 | 0 | 3.7443 | yes |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:tram | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| ireland_5g:static | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| ireland_5g:static | volatile | 356 | 0.0084 | 0.030 | 0.1461 | 0 | 0.1761 | yes |
| ireland_5g:static | after_stall | 9 | 0.3333 | 0.030 | 5.7778 | 0 | 5.8078 | yes |
| ireland_5g:static | low_buffer | 13 | 0.3077 | 0.030 | 4.0000 | 0 | 4.0300 | yes |
| norway_3g:bus | global | 276 | 0.1123 | 0.030 | 0.1884 | 0 | 0.2184 | yes |
| norway_3g:bus | low_level | 33 | 0.0303 | 0.030 | 1.5758 | 0 | 1.6058 | yes |
| norway_3g:bus | volatile | 21 | 0.0476 | 0.030 | 2.4762 | 0 | 2.5062 | yes |
| norway_3g:bus | after_stall | 69 | 0.2029 | 0.030 | 0.7536 | 0 | 0.7836 | yes |
| norway_3g:bus | low_buffer | 73 | 0.2877 | 0.030 | 0.7123 | 0 | 0.7423 | yes |
| norway_3g:train | global | 322 | 0.0994 | 0.030 | 0.1615 | 0 | 0.1915 | yes |
| norway_3g:train | low_level | 142 | 0.1268 | 0.030 | 0.3662 | 0 | 0.3962 | yes |
| norway_3g:train | volatile | 45 | 0.1556 | 0.030 | 1.1556 | 0 | 1.1856 | yes |
| norway_3g:train | after_stall | 64 | 0.2031 | 0.030 | 0.8125 | 0 | 0.8425 | yes |
| norway_3g:train | low_buffer | 75 | 0.2133 | 0.030 | 0.6933 | 0 | 0.7233 | yes |
| ireland_5g:driving | global | 782 | 0.0614 | 0.030 | 0.0665 | 0 | 0.0965 | yes |
| ireland_5g:driving | volatile | 328 | 0.0274 | 0.030 | 0.1585 | 0 | 0.1885 | yes |
| ireland_5g:driving | after_stall | 98 | 0.2143 | 0.030 | 0.5306 | 0 | 0.5606 | yes |
| ireland_5g:driving | low_buffer | 110 | 0.2818 | 0.030 | 0.4727 | 0 | 0.5027 | yes |
| norway_3g:ferry | global | 552 | 0.0815 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| norway_3g:ferry | low_level | 146 | 0.0616 | 0.030 | 0.3562 | 0 | 0.3862 | yes |
| norway_3g:ferry | volatile | 64 | 0.0938 | 0.030 | 0.8125 | 0 | 0.8425 | yes |
| norway_3g:ferry | after_stall | 94 | 0.1915 | 0.030 | 0.5532 | 0 | 0.5832 | yes |
| norway_3g:ferry | low_buffer | 122 | 0.2295 | 0.030 | 0.4262 | 0 | 0.4562 | yes |
| norway_3g:metro | global | 368 | 0.0707 | 0.030 | 0.1413 | 0 | 0.1713 | yes |
| norway_3g:metro | low_level | 113 | 0.1327 | 0.030 | 0.4602 | 0 | 0.4902 | yes |
| norway_3g:metro | volatile | 30 | 0.4000 | 0.030 | 1.7333 | 0 | 1.7633 | yes |
| norway_3g:metro | after_stall | 37 | 0.4595 | 0.030 | 1.4054 | 0 | 1.4354 | yes |
| norway_3g:metro | low_buffer | 55 | 0.4000 | 0.030 | 0.9455 | 0 | 0.9755 | yes |
| norway_3g:car | global | 46 | 0.0217 | 0.030 | 1.1304 | 0 | 1.1604 | yes |
| norway_3g:car | after_stall | 3 | 0.0000 | 0.030 | 17.3333 | 0 | 17.3633 | yes |
| norway_3g:car | low_buffer | 2 | 0.5000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |
| all scenarios, one client | global | 3358 | 0.0310 | 0.030 | 0.0155 | 0 | 0.0455 | yes |
| all scenarios, one client | low_level | 448 | 0.0647 | 0.030 | 0.1161 | 0 | 0.1461 | yes |
| all scenarios, one client | volatile | 904 | 0.0354 | 0.030 | 0.0575 | 0 | 0.0875 | yes |
| all scenarios, one client | after_stall | 227 | 0.1806 | 0.030 | 0.2291 | 0 | 0.2591 | yes |
| all scenarios, one client | low_buffer | 275 | 0.1891 | 0.030 | 0.1891 | 0 | 0.2191 | yes |

## Stall budget streams of x20_glob#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds |
|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:car | volatile | 11 | 0.0000 | 0.030 | 4.7273 | 0 | 4.7573 | yes |
| belgium_4g:car | low_buffer | 1 | 0.0000 | 0.030 | 52.0000 | 0 | 52.0300 | yes |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes |
| belgium_4g:bus | volatile | 14 | 0.0000 | 0.030 | 3.7143 | 0 | 3.7443 | yes |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:tram | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| ireland_5g:static | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| ireland_5g:static | volatile | 356 | 0.0084 | 0.030 | 0.1461 | 0 | 0.1761 | yes |
| ireland_5g:static | after_stall | 9 | 0.3333 | 0.030 | 5.7778 | 0 | 5.8078 | yes |
| ireland_5g:static | low_buffer | 13 | 0.3077 | 0.030 | 4.0000 | 0 | 4.0300 | yes |
| norway_3g:bus | global | 276 | 0.1123 | 0.030 | 0.1884 | 0 | 0.2184 | yes |
| norway_3g:bus | low_level | 33 | 0.0303 | 0.030 | 1.5758 | 0 | 1.6058 | yes |
| norway_3g:bus | volatile | 21 | 0.0476 | 0.030 | 2.4762 | 0 | 2.5062 | yes |
| norway_3g:bus | after_stall | 69 | 0.2029 | 0.030 | 0.7536 | 0 | 0.7836 | yes |
| norway_3g:bus | low_buffer | 73 | 0.2877 | 0.030 | 0.7123 | 0 | 0.7423 | yes |
| norway_3g:train | global | 322 | 0.0994 | 0.030 | 0.1615 | 0 | 0.1915 | yes |
| norway_3g:train | low_level | 142 | 0.1268 | 0.030 | 0.3662 | 0 | 0.3962 | yes |
| norway_3g:train | volatile | 45 | 0.1556 | 0.030 | 1.1556 | 0 | 1.1856 | yes |
| norway_3g:train | after_stall | 64 | 0.2031 | 0.030 | 0.8125 | 0 | 0.8425 | yes |
| norway_3g:train | low_buffer | 75 | 0.2133 | 0.030 | 0.6933 | 0 | 0.7233 | yes |
| ireland_5g:driving | global | 782 | 0.0639 | 0.030 | 0.0665 | 0 | 0.0965 | yes |
| ireland_5g:driving | volatile | 336 | 0.0238 | 0.030 | 0.1548 | 0 | 0.1848 | yes |
| ireland_5g:driving | after_stall | 104 | 0.2115 | 0.030 | 0.5000 | 0 | 0.5300 | yes |
| ireland_5g:driving | low_buffer | 106 | 0.3019 | 0.030 | 0.4906 | 0 | 0.5206 | yes |
| norway_3g:ferry | global | 552 | 0.0815 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| norway_3g:ferry | low_level | 146 | 0.0616 | 0.030 | 0.3562 | 0 | 0.3862 | yes |
| norway_3g:ferry | volatile | 64 | 0.0938 | 0.030 | 0.8125 | 0 | 0.8425 | yes |
| norway_3g:ferry | after_stall | 94 | 0.1915 | 0.030 | 0.5532 | 0 | 0.5832 | yes |
| norway_3g:ferry | low_buffer | 122 | 0.2295 | 0.030 | 0.4262 | 0 | 0.4562 | yes |
| norway_3g:metro | global | 368 | 0.0707 | 0.030 | 0.1413 | 0 | 0.1713 | yes |
| norway_3g:metro | low_level | 113 | 0.1327 | 0.030 | 0.4602 | 0 | 0.4902 | yes |
| norway_3g:metro | volatile | 30 | 0.4000 | 0.030 | 1.7333 | 0 | 1.7633 | yes |
| norway_3g:metro | after_stall | 37 | 0.4595 | 0.030 | 1.4054 | 0 | 1.4354 | yes |
| norway_3g:metro | low_buffer | 55 | 0.4000 | 0.030 | 0.9455 | 0 | 0.9755 | yes |
| norway_3g:car | global | 46 | 0.0217 | 0.030 | 1.1304 | 0 | 1.1604 | yes |
| norway_3g:car | after_stall | 3 | 0.0000 | 0.030 | 17.3333 | 0 | 17.3633 | yes |
| norway_3g:car | low_buffer | 2 | 0.5000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |
| all scenarios, one client | global | 3358 | 0.0319 | 0.030 | 0.0155 | 0 | 0.0455 | yes |
| all scenarios, one client | low_level | 463 | 0.0734 | 0.030 | 0.1123 | 0 | 0.1423 | yes |
| all scenarios, one client | volatile | 911 | 0.0307 | 0.030 | 0.0571 | 0 | 0.0871 | yes |
| all scenarios, one client | after_stall | 229 | 0.1878 | 0.030 | 0.2271 | 0 | 0.2571 | yes |
| all scenarios, one client | low_buffer | 262 | 0.2137 | 0.030 | 0.1985 | 0 | 0.2285 | yes |

## Stall budget streams of x20_fixed#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds |
|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:car | volatile | 11 | 0.0000 | 0.030 | 4.7273 | 0 | 4.7573 | yes |
| belgium_4g:car | low_buffer | 1 | 0.0000 | 0.030 | 52.0000 | 0 | 52.0300 | yes |
| belgium_4g:bus | global | 184 | 0.0000 | 0.030 | 0.2826 | 0 | 0.3126 | yes |
| belgium_4g:bus | volatile | 14 | 0.0000 | 0.030 | 3.7143 | 0 | 3.7443 | yes |
| belgium_4g:tram | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes |
| belgium_4g:tram | volatile | 12 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |
| ireland_5g:static | global | 552 | 0.0091 | 0.030 | 0.0942 | 0 | 0.1242 | yes |
| ireland_5g:static | volatile | 356 | 0.0084 | 0.030 | 0.1461 | 0 | 0.1761 | yes |
| ireland_5g:static | after_stall | 9 | 0.3333 | 0.030 | 5.7778 | 0 | 5.8078 | yes |
| ireland_5g:static | low_buffer | 13 | 0.3077 | 0.030 | 4.0000 | 0 | 4.0300 | yes |
| norway_3g:bus | global | 276 | 0.1123 | 0.030 | 0.1884 | 0 | 0.2184 | yes |
| norway_3g:bus | low_level | 33 | 0.0303 | 0.030 | 1.5758 | 0 | 1.6058 | yes |
| norway_3g:bus | volatile | 21 | 0.0476 | 0.030 | 2.4762 | 0 | 2.5062 | yes |
| norway_3g:bus | after_stall | 69 | 0.2029 | 0.030 | 0.7536 | 0 | 0.7836 | yes |
| norway_3g:bus | low_buffer | 73 | 0.2877 | 0.030 | 0.7123 | 0 | 0.7423 | yes |
| norway_3g:train | global | 322 | 0.1149 | 0.030 | 0.1615 | 0 | 0.1915 | yes |
| norway_3g:train | low_level | 142 | 0.1268 | 0.030 | 0.3662 | 0 | 0.3962 | yes |
| norway_3g:train | volatile | 45 | 0.1556 | 0.030 | 1.1556 | 0 | 1.1856 | yes |
| norway_3g:train | after_stall | 69 | 0.2609 | 0.030 | 0.7536 | 0 | 0.7836 | yes |
| norway_3g:train | low_buffer | 79 | 0.2658 | 0.030 | 0.6582 | 0 | 0.6882 | yes |
| ireland_5g:driving | global | 782 | 0.1905 | 0.030 | 0.0665 | 0 | 0.0965 | NO |
| ireland_5g:driving | volatile | 349 | 0.0888 | 0.030 | 0.1490 | 0 | 0.1790 | yes |
| ireland_5g:driving | after_stall | 250 | 0.4160 | 0.030 | 0.2080 | 0 | 0.2380 | NO |
| ireland_5g:driving | low_buffer | 251 | 0.4781 | 0.030 | 0.2072 | 0 | 0.2372 | NO |
| norway_3g:ferry | global | 552 | 0.1486 | 0.030 | 0.0942 | 0 | 0.1242 | NO |
| norway_3g:ferry | low_level | 146 | 0.0616 | 0.030 | 0.3562 | 0 | 0.3862 | yes |
| norway_3g:ferry | volatile | 63 | 0.0952 | 0.030 | 0.8254 | 0 | 0.8554 | yes |
| norway_3g:ferry | after_stall | 131 | 0.3893 | 0.030 | 0.3969 | 0 | 0.4269 | yes |
| norway_3g:ferry | low_buffer | 158 | 0.3987 | 0.030 | 0.3291 | 0 | 0.3591 | NO |
| norway_3g:metro | global | 368 | 0.0707 | 0.030 | 0.1413 | 0 | 0.1713 | yes |
| norway_3g:metro | low_level | 113 | 0.1327 | 0.030 | 0.4602 | 0 | 0.4902 | yes |
| norway_3g:metro | volatile | 30 | 0.4000 | 0.030 | 1.7333 | 0 | 1.7633 | yes |
| norway_3g:metro | after_stall | 37 | 0.4595 | 0.030 | 1.4054 | 0 | 1.4354 | yes |
| norway_3g:metro | low_buffer | 55 | 0.4000 | 0.030 | 0.9455 | 0 | 0.9755 | yes |
| norway_3g:car | global | 46 | 0.0217 | 0.030 | 1.1304 | 0 | 1.1604 | yes |
| norway_3g:car | after_stall | 3 | 0.0000 | 0.030 | 17.3333 | 0 | 17.3633 | yes |
| norway_3g:car | low_buffer | 2 | 0.5000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |
| all scenarios, one client | global | 3358 | 0.0986 | 0.030 | 0.0155 | 0 | 0.0455 | NO |
| all scenarios, one client | low_level | 434 | 0.0991 | 0.030 | 0.1198 | 0 | 0.1498 | yes |
| all scenarios, one client | volatile | 901 | 0.0666 | 0.030 | 0.0577 | 0 | 0.0877 | yes |
| all scenarios, one client | after_stall | 568 | 0.3644 | 0.030 | 0.0915 | 0 | 0.1215 | NO |
| all scenarios, one client | low_buffer | 632 | 0.3987 | 0.030 | 0.0823 | 0 | 0.1123 | NO |

## Stall budget streams of a01_reg#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds |
|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.010 | 0.3768 | 0 | 0.3868 | yes |
| belgium_4g:car | volatile | 9 | 0.0000 | 0.010 | 5.7778 | 0 | 5.7878 | yes |
| belgium_4g:bus | global | 184 | 0.0000 | 0.010 | 0.2826 | 0 | 0.2926 | yes |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.010 | 4.3333 | 0 | 4.3433 | yes |
| belgium_4g:tram | global | 138 | 0.0000 | 0.010 | 0.3768 | 0 | 0.3868 | yes |
| belgium_4g:tram | volatile | 10 | 0.0000 | 0.010 | 5.2000 | 0 | 5.2100 | yes |
| ireland_5g:static | global | 552 | 0.0036 | 0.010 | 0.0942 | 0 | 0.1042 | yes |
| ireland_5g:static | volatile | 344 | 0.0029 | 0.010 | 0.1512 | 0 | 0.1612 | yes |
| ireland_5g:static | after_stall | 5 | 0.2000 | 0.010 | 10.4000 | 0 | 10.4100 | yes |
| ireland_5g:static | low_buffer | 3 | 0.0000 | 0.010 | 17.3333 | 0 | 17.3433 | yes |
| norway_3g:bus | global | 276 | 0.0036 | 0.010 | 0.1884 | 0 | 0.1984 | yes |
| norway_3g:bus | low_level | 24 | 0.0000 | 0.010 | 2.1667 | 0 | 2.1767 | yes |
| norway_3g:bus | volatile | 25 | 0.0400 | 0.010 | 2.0800 | 0 | 2.0900 | yes |
| norway_3g:bus | after_stall | 3 | 0.0000 | 0.010 | 17.3333 | 0 | 17.3433 | yes |
| norway_3g:bus | low_buffer | 2 | 0.5000 | 0.010 | 26.0000 | 0 | 26.0100 | yes |
| norway_3g:train | global | 322 | 0.0280 | 0.010 | 0.1615 | 0 | 0.1715 | yes |
| norway_3g:train | low_level | 163 | 0.0491 | 0.010 | 0.3190 | 0 | 0.3290 | yes |
| norway_3g:train | volatile | 65 | 0.0769 | 0.010 | 0.8000 | 0 | 0.8100 | yes |
| norway_3g:train | after_stall | 22 | 0.1818 | 0.010 | 2.3636 | 0 | 2.3736 | yes |
| norway_3g:train | low_buffer | 19 | 0.2632 | 0.010 | 2.7368 | 0 | 2.7468 | yes |
| ireland_5g:driving | global | 782 | 0.0128 | 0.010 | 0.0665 | 0 | 0.0765 | yes |
| ireland_5g:driving | volatile | 354 | 0.0141 | 0.010 | 0.1469 | 0 | 0.1569 | yes |
| ireland_5g:driving | after_stall | 26 | 0.0385 | 0.010 | 2.0000 | 0 | 2.0100 | yes |
| ireland_5g:driving | low_buffer | 20 | 0.0500 | 0.010 | 2.6000 | 0 | 2.6100 | yes |
| norway_3g:ferry | global | 552 | 0.0091 | 0.010 | 0.0942 | 0 | 0.1042 | yes |
| norway_3g:ferry | low_level | 176 | 0.0227 | 0.010 | 0.2955 | 0 | 0.3055 | yes |
| norway_3g:ferry | volatile | 92 | 0.0326 | 0.010 | 0.5652 | 0 | 0.5752 | yes |
| norway_3g:ferry | after_stall | 9 | 0.3333 | 0.010 | 5.7778 | 0 | 5.7878 | yes |
| norway_3g:ferry | low_buffer | 11 | 0.2727 | 0.010 | 4.7273 | 0 | 4.7373 | yes |
| norway_3g:metro | global | 368 | 0.0435 | 0.010 | 0.1413 | 0 | 0.1513 | yes |
| norway_3g:metro | low_level | 139 | 0.1007 | 0.010 | 0.3741 | 0 | 0.3841 | yes |
| norway_3g:metro | volatile | 30 | 0.2667 | 0.010 | 1.7333 | 0 | 1.7433 | yes |
| norway_3g:metro | after_stall | 17 | 0.7647 | 0.010 | 3.0588 | 0 | 3.0688 | yes |
| norway_3g:metro | low_buffer | 17 | 0.8235 | 0.010 | 3.0588 | 0 | 3.0688 | yes |
| norway_3g:car | global | 46 | 0.0000 | 0.010 | 1.1304 | 0 | 1.1404 | yes |
| norway_3g:car | low_level | 2 | 0.0000 | 0.010 | 26.0000 | 0 | 26.0100 | yes |
| all scenarios, one client | global | 3358 | 0.0128 | 0.010 | 0.0155 | 0 | 0.0255 | yes |
| all scenarios, one client | low_level | 504 | 0.0516 | 0.010 | 0.1032 | 0 | 0.1132 | yes |
| all scenarios, one client | volatile | 943 | 0.0244 | 0.010 | 0.0551 | 0 | 0.0651 | yes |
| all scenarios, one client | after_stall | 82 | 0.2683 | 0.010 | 0.6341 | 0 | 0.6441 | yes |
| all scenarios, one client | low_buffer | 73 | 0.3288 | 0.010 | 0.7123 | 0 | 0.7223 | yes |

## Stall budget streams of a05_reg#0 (validation)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds |
|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.050 | 0.3768 | 0 | 0.4268 | yes |
| belgium_4g:car | volatile | 9 | 0.0000 | 0.050 | 5.7778 | 0 | 5.8278 | yes |
| belgium_4g:bus | global | 184 | 0.0000 | 0.050 | 0.2826 | 0 | 0.3326 | yes |
| belgium_4g:bus | volatile | 12 | 0.0000 | 0.050 | 4.3333 | 0 | 4.3833 | yes |
| belgium_4g:tram | global | 138 | 0.0000 | 0.050 | 0.3768 | 0 | 0.4268 | yes |
| belgium_4g:tram | volatile | 10 | 0.0000 | 0.050 | 5.2000 | 0 | 5.2500 | yes |
| ireland_5g:static | global | 552 | 0.0036 | 0.050 | 0.0942 | 0 | 0.1442 | yes |
| ireland_5g:static | volatile | 344 | 0.0029 | 0.050 | 0.1512 | 0 | 0.2012 | yes |
| ireland_5g:static | after_stall | 5 | 0.2000 | 0.050 | 10.4000 | 0 | 10.4500 | yes |
| ireland_5g:static | low_buffer | 3 | 0.0000 | 0.050 | 17.3333 | 0 | 17.3833 | yes |
| norway_3g:bus | global | 276 | 0.0036 | 0.050 | 0.1884 | 0 | 0.2384 | yes |
| norway_3g:bus | low_level | 24 | 0.0000 | 0.050 | 2.1667 | 0 | 2.2167 | yes |
| norway_3g:bus | volatile | 25 | 0.0400 | 0.050 | 2.0800 | 0 | 2.1300 | yes |
| norway_3g:bus | after_stall | 3 | 0.0000 | 0.050 | 17.3333 | 0 | 17.3833 | yes |
| norway_3g:bus | low_buffer | 2 | 0.5000 | 0.050 | 26.0000 | 0 | 26.0500 | yes |
| norway_3g:train | global | 322 | 0.0280 | 0.050 | 0.1615 | 0 | 0.2115 | yes |
| norway_3g:train | low_level | 163 | 0.0491 | 0.050 | 0.3190 | 0 | 0.3690 | yes |
| norway_3g:train | volatile | 65 | 0.0769 | 0.050 | 0.8000 | 0 | 0.8500 | yes |
| norway_3g:train | after_stall | 22 | 0.1818 | 0.050 | 2.3636 | 0 | 2.4136 | yes |
| norway_3g:train | low_buffer | 19 | 0.2632 | 0.050 | 2.7368 | 0 | 2.7868 | yes |
| ireland_5g:driving | global | 782 | 0.0128 | 0.050 | 0.0665 | 0 | 0.1165 | yes |
| ireland_5g:driving | volatile | 354 | 0.0141 | 0.050 | 0.1469 | 0 | 0.1969 | yes |
| ireland_5g:driving | after_stall | 26 | 0.0385 | 0.050 | 2.0000 | 0 | 2.0500 | yes |
| ireland_5g:driving | low_buffer | 20 | 0.0500 | 0.050 | 2.6000 | 0 | 2.6500 | yes |
| norway_3g:ferry | global | 552 | 0.0091 | 0.050 | 0.0942 | 0 | 0.1442 | yes |
| norway_3g:ferry | low_level | 176 | 0.0227 | 0.050 | 0.2955 | 0 | 0.3455 | yes |
| norway_3g:ferry | volatile | 92 | 0.0326 | 0.050 | 0.5652 | 0 | 0.6152 | yes |
| norway_3g:ferry | after_stall | 9 | 0.3333 | 0.050 | 5.7778 | 0 | 5.8278 | yes |
| norway_3g:ferry | low_buffer | 11 | 0.2727 | 0.050 | 4.7273 | 0 | 4.7773 | yes |
| norway_3g:metro | global | 368 | 0.0435 | 0.050 | 0.1413 | 0 | 0.1913 | yes |
| norway_3g:metro | low_level | 139 | 0.1007 | 0.050 | 0.3741 | 0 | 0.4241 | yes |
| norway_3g:metro | volatile | 30 | 0.2667 | 0.050 | 1.7333 | 0 | 1.7833 | yes |
| norway_3g:metro | after_stall | 17 | 0.7647 | 0.050 | 3.0588 | 0 | 3.1088 | yes |
| norway_3g:metro | low_buffer | 17 | 0.8235 | 0.050 | 3.0588 | 0 | 3.1088 | yes |
| norway_3g:car | global | 46 | 0.0000 | 0.050 | 1.1304 | 0 | 1.1804 | yes |
| norway_3g:car | low_level | 2 | 0.0000 | 0.050 | 26.0000 | 0 | 26.0500 | yes |
| all scenarios, one client | global | 3358 | 0.0128 | 0.050 | 0.0155 | 0 | 0.0655 | yes |
| all scenarios, one client | low_level | 504 | 0.0516 | 0.050 | 0.1032 | 0 | 0.1532 | yes |
| all scenarios, one client | volatile | 941 | 0.0244 | 0.050 | 0.0553 | 0 | 0.1053 | yes |
| all scenarios, one client | after_stall | 82 | 0.2683 | 0.050 | 0.6341 | 0 | 0.6841 | yes |
| all scenarios, one client | low_buffer | 72 | 0.3333 | 0.050 | 0.7222 | 0 | 0.7722 | yes |
