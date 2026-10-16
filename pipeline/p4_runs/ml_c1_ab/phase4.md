# Phase 4 / loop: candidate c1 on dev-select (1500 windows, physics v4 + A1, 5 seeds)

> dev-select is the selection set (2 candidate runs scored on it so far: ml_c1, ml_c1_ab). Not evidence; dev-confirm and the sealed test are.

Primary comparator by rule: **ttp_mpc**; near-best set ['ttp_mpc', 'pensieve_puffer', 'mpc']; added back: ['mpc'].

## PREREG4 gate: **FAIL**

| component vs ttp_mpc, pensieve_puffer, mpc | ML minus B (good direction) | boundary | 95% CI | p | pass |
|---|---|---|---|---|---|
| ttp_mpc: qoe_lin_NI | +0.0741 | -0.2259 | [+0.0243, +0.1267] | 0.0001 | True |
| ttp_mpc: rebuffer_s_sup | +0.0761 | +0.0000 | [+0.0393, +0.1198] | 0.0001 | True |
| ttp_mpc: rebuffer_ratio_sup | +0.0003 | +0.0000 | [+0.0002, +0.0006] | 0.0001 | True |
| ttp_mpc: stall_count_sup | +0.0476 | +0.0000 | [+0.0313, +0.0649] | 0.0001 | True |
| ttp_mpc: longest_stall_s_sup | +0.0512 | +0.0000 | [+0.0254, +0.0799] | 0.0001 | True |
| ttp_mpc: stalled_sup | +0.0349 | +0.0000 | [+0.0235, +0.0469] | 0.0001 | True |
| ttp_mpc: startup_NI | +0.7570 | -0.2500 | [+0.6818, +0.8247] | 0.0001 | True |
| pensieve_puffer: qoe_lin_NI | +0.1844 | -0.2237 | [+0.1214, +0.2488] | 0.0001 | True |
| pensieve_puffer: rebuffer_s_sup | +0.2920 | +0.0000 | [+0.2073, +0.3835] | 0.0001 | True |
| pensieve_puffer: rebuffer_ratio_sup | +0.0014 | +0.0000 | [+0.0010, +0.0019] | 0.0001 | True |
| pensieve_puffer: stall_count_sup | +0.3549 | +0.0000 | [+0.2528, +0.4728] | 0.0001 | True |
| pensieve_puffer: longest_stall_s_sup | +0.0880 | +0.0000 | [+0.0557, +0.1201] | 0.0001 | True |
| pensieve_puffer: stalled_sup | +0.0616 | +0.0000 | [+0.0457, +0.0785] | 0.0001 | True |
| pensieve_puffer: startup_NI | -0.3333 | -0.2500 | [-0.3828, -0.2965] | 1.0 | False |
| mpc: qoe_lin_NI | +0.1957 | -0.2235 | [+0.1417, +0.2496] | 0.0001 | True |
| mpc: rebuffer_s_sup | +0.2035 | +0.0000 | [+0.1556, +0.2530] | 0.0001 | True |
| mpc: rebuffer_ratio_sup | +0.0010 | +0.0000 | [+0.0008, +0.0012] | 0.0001 | True |
| mpc: stall_count_sup | +0.2443 | +0.0000 | [+0.2017, +0.2893] | 0.0001 | True |
| mpc: longest_stall_s_sup | +0.1278 | +0.0000 | [+0.0974, +0.1605] | 0.0001 | True |
| mpc: stalled_sup | +0.1136 | +0.0000 | [+0.0954, +0.1320] | 0.0001 | True |
| mpc: startup_NI | +0.4862 | -0.2500 | [+0.4265, +0.5395] | 0.0001 | True |

## Against each primary baseline (W better, T tie, L worse; secondary for non-comparators)

| baseline | qoe_lin NI | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | startup NI |
|---|---|---|---|---|---|---|---|
| ttp_mpc | W | W | W | W | W | W | W |
| pensieve_puffer | W | W | W | W | W | W | L |
| bola | W | L | L | L | L | L | L |

## Means (ML = per-window mean over 5 seeds)

| controller | qoe_lin | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | bitrate_mbps | switches | startup_s | abandons |
|---|---|---|---|---|---|---|---|---|---|---|
| **ML c1** | 11.3697 | 0.7661 | 0.0021 | 0.1891 | 0.1097 | 0.0444 | 12.5534 | 5.1713 | 0.9143 | 1.2620 |
| ttp_mpc (primary) | 11.2956 | 0.8422 | 0.0024 | 0.2367 | 0.1609 | 0.0793 | 12.8891 | 5.7533 | 1.6712 | 1.5100 |
| pensieve_puffer (primary) | 11.1853 | 1.0581 | 0.0035 | 0.5440 | 0.1977 | 0.1060 | 12.3416 | 5.3147 | 0.5809 | 1.1200 |
| bola (primary) | 10.7627 | 0.7310 | 0.0019 | 0.1580 | 0.0734 | 0.0207 | 11.6518 | 4.8420 | 0.4657 | 0.6860 |

### Appendix (non-primary, Amendment P4-1): the other baselines on dev-select

| controller | qoe_lin | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | bitrate_mbps | switches | startup_s | abandons |
|---|---|---|---|---|---|---|---|---|---|---|
| mpc | 11.1740 | 0.9696 | 0.0031 | 0.4333 | 0.2376 | 0.1580 | 12.7290 | 6.7973 | 1.4005 | 1.8627 |
| bba0 | 11.0035 | 0.9705 | 0.0030 | 0.3207 | 0.2026 | 0.0813 | 12.2299 | 8.3040 | 0.4657 | 2.1800 |
| dashjs_throughput | 10.8913 | 0.7514 | 0.0020 | 0.1787 | 0.0849 | 0.0340 | 12.2772 | 5.7200 | 1.5229 | 0.9640 |
| robustmpc | 10.6939 | 0.7296 | 0.0019 | 0.1640 | 0.0786 | 0.0273 | 11.9589 | 5.2600 | 1.4005 | 0.9720 |
| dashjs_dynamic | 10.6125 | 0.7509 | 0.0020 | 0.1707 | 0.0863 | 0.0273 | 11.9069 | 5.2867 | 1.4218 | 0.8813 |
| hlsjs | 10.5863 | 0.8819 | 0.0026 | 0.3113 | 0.1280 | 0.0547 | 11.8639 | 4.0233 | 1.4218 | 1.2647 |
| pensieve_ctrl13 | 10.3876 | 0.8167 | 0.0023 | 0.2567 | 0.1179 | 0.0527 | 11.3598 | 5.0180 | 0.5056 | 0.7747 |
| pensieve_v12 | 10.3262 | 0.7806 | 0.0021 | 0.2180 | 0.1007 | 0.0440 | 11.2479 | 5.0607 | 0.5206 | 0.6940 |
| festive | 3.7363 | 0.7110 | 0.0018 | 0.1540 | 0.0532 | 0.0120 | 4.3988 | 6.7580 | 0.4657 | 0.2673 |

Seed spread: ml_s0 QoE 11.376 rebuf 0.770 stalled 4.5%, ml_s1 QoE 11.368 rebuf 0.774 stalled 4.5%, ml_s2 QoE 11.369 rebuf 0.774 stalled 4.5%, ml_s3 QoE 11.368 rebuf 0.751 stalled 4.5%, ml_s4 QoE 11.368 rebuf 0.763 stalled 4.3%
