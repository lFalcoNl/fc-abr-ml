# GPS scenarios, easy to hard (faithful linear QoE, mu = 16; higher is better)

| L | network | env | ewma | bola | robustmpc | pensieve | pensieve_v11 | comyco | fcabr_v8 | fcabr_v10 | fcabr_v11 | ceiling | best non-ceiling |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4G Belgium | car | 13.05 | 12.78 | 14.09 | 14.30 | 14.75 | 15.11 | 13.55 | 13.55 | 14.16 | 15.14 | comyco |
| 2 | 5G Ireland | static | 15.81 | 14.74 | 15.81 | 12.20 | 15.00 | 15.36 | 15.00 | 15.00 | 15.00 | 15.81 | ewma |
| 3 | 5G Ireland | driving | -0.22 | 1.04 | 1.20 | 0.20 | 0.41 | -1.43 | 0.74 | 0.45 | 1.13 | 1.77 | robustmpc |
| 4 | 4G Belgium | bus | 11.75 | 10.75 | 11.18 | 12.13 | 9.10 | 11.99 | 11.38 | 11.38 | 10.73 | 13.63 | pensieve |
| 5 | 4G Belgium | train | 13.07 | 12.75 | 12.45 | 12.94 | 12.50 | 12.58 | 12.20 | 12.53 | 12.87 | 14.32 | ewma |
| 6 | 3G Norway | train | -0.61 | 0.64 | 0.46 | 0.44 | 0.35 | -2.50 | 0.64 | 0.61 | 0.56 | 0.87 | fcabr_v8 |
| 7 | 3G Norway | ferry | -1.14 | 0.00 | -0.46 | -0.10 | -0.26 | -1.78 | 0.02 | 0.02 | -0.26 | 0.31 | fcabr_v8 |
| 8 | 4G Belgium | foot | 5.61 | 7.41 | 7.31 | 4.33 | 1.71 | 4.72 | 4.83 | 5.49 | 5.13 | 10.09 | bola |
| 9 | 3G Norway | bus | -1.07 | 0.42 | -0.03 | 0.45 | 0.60 | -2.86 | 0.01 | 0.11 | 0.03 | 1.15 | pensieve_v11 |
| 10 | 3G Norway | metro | -41.92 | -31.90 | -33.50 | -5.43 | -0.32 | -81.61 | -26.55 | -26.55 | -0.32 | -0.32 | fcabr_v11 |

Rebuffering (s) per scenario:

| L | ewma | bola | robustmpc | pensieve | pensieve_v11 | comyco | fcabr_v8 | fcabr_v10 | fcabr_v11 | ceiling |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 11.6 | 0.0 | 0.0 | 0.0 | 0.0 |
| 4 | 0.0 | 0.0 | 0.0 | 2.7 | 18.5 | 4.5 | 1.9 | 1.9 | 0.0 | 0.0 |
| 5 | 0.0 | 0.0 | 0.0 | 0.0 | 4.3 | 3.6 | 0.0 | 0.0 | 0.0 | 0.0 |
| 6 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 7 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 7.6 | 0.0 | 0.0 | 0.0 | 0.0 |
| 8 | 4.6 | 0.0 | 0.0 | 12.8 | 23.4 | 22.4 | 11.9 | 8.4 | 0.0 | 0.0 |
| 9 | 2.5 | 1.6 | 1.8 | 0.0 | 0.0 | 14.5 | 2.9 | 2.4 | 2.8 | 0.0 |
| 10 | 149.5 | 117.4 | 121.0 | 19.8 | 0.0 | 300.9 | 97.8 | 97.8 | 0.0 | 0.0 |

# Whole GPS pool: 178 windows, 39 recordings

| controller | mean QoE | bitrate Mb/s | rebuffer s | windows won (best of roster) |
|---|---|---|---|---|
| ewma | 8.479 | 10.77 | 3.02 | 34 |
| bola | 8.775 | 10.16 | 1.36 | 18 |
| robustmpc | 8.346 | 9.61 | 1.35 | 20 |
| fcabr_safe | 8.315 | 10.74 | 2.59 | 33 |
| pensieve | 7.666 | 9.19 | 1.65 | 3 |
| comyco | 5.153 | 11.72 | 19.61 | 54 |
| fcabr_v8 | 8.648 | 9.94 | 1.29 | 11 |
| fcabr_v10 | 8.591 | 9.87 | 1.26 | 13 |
| fcabr_v11 | 8.554 | 9.52 | 0.45 | 6 |
| pensieve_v11 | 8.373 | 10.45 | 4.67 | 23 |
| ceiling | 11.152 | 11.95 | 0.18 | - |

## fcabr_v8 vs each baseline, clustered by recording (n = 39)

| baseline | mean diff (QoE) | % of baseline | recordings won | p | p_adj (BH) |
|---|---|---|---|---|---|
| ewma | +0.223 | +2.6% | 22/39 | 0.394 | 0.552 |
| bola | -0.077 | -0.9% | 19/39 | 0.602 | 0.703 |
| robustmpc | +0.395 | +4.7% | 27/39 | 0.0182 | 0.0637 |
| fcabr_safe | +0.460 | +5.5% | 23/39 | 0.227 | 0.446 |
| pensieve | +0.406 | +5.3% | 26/39 | 0.255 | 0.446 |
| pensieve_v11 | -0.104 | -1.2% | 20/39 | 0.788 | 0.788 |
| comyco | +3.617 | +70.2% | 18/39 | 0.018 | 0.0637 |

## fcabr_v8 by network (pool)

| network | windows | bola | robustmpc | pensieve | pensieve_v11 | fcabr_v8 | ceiling |
|---|---|---|---|---|---|---|---|
| 3G Norway | 21 | -1.98 | -2.32 | -0.65 | -0.39 | -1.65 | 0.30 |
| 4G Belgium | 22 | 12.54 | 12.40 | 12.89 | 12.83 | 12.71 | 14.58 |
| 5G Ireland | 135 | 9.83 | 9.34 | 8.11 | 9.01 | 9.59 | 12.28 |

## fcabr_v10 vs each baseline, clustered by recording (n = 39)

| baseline | mean diff (QoE) | % of baseline | recordings won | p | p_adj (BH) |
|---|---|---|---|---|---|
| ewma | +0.159 | +1.9% | 23/39 | 0.551 | 0.643 |
| bola | -0.141 | -1.6% | 19/39 | 0.362 | 0.507 |
| robustmpc | +0.331 | +4.0% | 26/39 | 0.0475 | 0.166 |
| fcabr_safe | +0.395 | +4.8% | 23/39 | 0.304 | 0.507 |
| pensieve | +0.342 | +4.5% | 26/39 | 0.336 | 0.507 |
| pensieve_v11 | -0.169 | -2.0% | 20/39 | 0.664 | 0.664 |
| comyco | +3.552 | +68.9% | 19/39 | 0.02 | 0.14 |

## fcabr_v10 by network (pool)

| network | windows | bola | robustmpc | pensieve | pensieve_v11 | fcabr_v10 | ceiling |
|---|---|---|---|---|---|---|---|
| 3G Norway | 21 | -1.98 | -2.32 | -0.65 | -0.39 | -1.66 | 0.30 |
| 4G Belgium | 22 | 12.54 | 12.40 | 12.89 | 12.83 | 12.65 | 14.58 |
| 5G Ireland | 135 | 9.83 | 9.34 | 8.11 | 9.01 | 9.52 | 12.28 |

## fcabr_v11 vs each baseline, clustered by recording (n = 39)

| baseline | mean diff (QoE) | % of baseline | recordings won | p | p_adj (BH) |
|---|---|---|---|---|---|
| ewma | +0.515 | +6.1% | 20/39 | 0.36 | 0.42 |
| bola | +0.214 | +2.4% | 18/39 | 0.613 | 0.613 |
| robustmpc | +0.687 | +8.2% | 26/39 | 0.118 | 0.276 |
| fcabr_safe | +0.751 | +9.0% | 20/39 | 0.275 | 0.42 |
| pensieve | +0.698 | +9.1% | 28/39 | 0.000182 | 0.00127 |
| pensieve_v11 | +0.187 | +2.2% | 16/39 | 0.347 | 0.42 |
| comyco | +3.908 | +75.8% | 19/39 | 0.0203 | 0.0709 |

## fcabr_v11 by network (pool)

| network | windows | bola | robustmpc | pensieve | pensieve_v11 | fcabr_v11 | ceiling |
|---|---|---|---|---|---|---|---|
| 3G Norway | 21 | -1.98 | -2.32 | -0.65 | -0.39 | -0.47 | 0.30 |
| 4G Belgium | 22 | 12.54 | 12.40 | 12.89 | 12.83 | 12.89 | 14.58 |
| 5G Ireland | 135 | 9.83 | 9.34 | 8.11 | 9.01 | 9.25 | 12.28 |
