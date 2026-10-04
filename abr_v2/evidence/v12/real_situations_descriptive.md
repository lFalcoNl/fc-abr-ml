# Real GPS test pool by situation (DESCRIPTIVE, post hoc; pool scored once)

| situation | windows | recordings | ewma | bola | robustmpc | fcabr_safe | pensieve_v12 | pensieve_v11 | comyco_v12 | arbiter | ML minus best baseline | ML rank |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| good-stable | 31 | 19 | 11.27 | 10.81 | 10.39 | 10.81 | 11.23 | 11.41 | 10.65 | 11.26 | -0.15 vs pensieve_v11 | 3/8 |
| good-volatile | 113 | 24 | 8.64 | 8.41 | 7.83 | 7.63 | 7.54 | 8.27 | 7.13 | 7.95 | -0.69 vs ewma | 4/8 |
| medium | 15 | 11 | -1.47 | 0.08 | -0.16 | -1.67 | -1.53 | -1.32 | -11.64 | -1.19 | -1.27 vs bola | 3/8 |
| poor | 14 | 4 | -1.99 | -0.46 | -0.68 | -1.56 | -0.31 | -0.32 | -0.40 | -0.31 | -0.01 vs pensieve_v12 | 2/8 |
| outage-heavy | 5 | 5 | -12.34 | -11.11 | -9.35 | -10.53 | -9.22 | -8.38 | -8.21 | -8.89 | -0.68 vs comyco_v12 | 3/8 |

Windows per situation and network: good-stable: 4G Belgium 18, 5G Ireland 13; good-volatile: 5G Ireland 109, 4G Belgium 4; medium: 5G Ireland 11, 3G Norway 4; poor: 3G Norway 14; outage-heavy: 5G Ireland 2, 3G Norway 3
