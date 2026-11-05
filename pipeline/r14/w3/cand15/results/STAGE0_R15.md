# R15 Stage 0 (offline, SEL 1200 imod K76 V4)

| arm | V4 match | |dSSIM| slow / normal / pooled | rung-mix part s/n/p | switch part s/n/p | switches/session p | Yin p |
|---|---|---|---|---|---|---|
| ML pick f100 | 1200/1200 | 0.7412 / 0.7217 / 0.7315 | 0.5018 / 0.5460 / 0.5239 | 0.2394 / 0.1757 / 0.2075 | 3.64 | 3962.2 |
| Fugu (mode c) | 1200/1200 | 0.7266 / 0.6239 / 0.6752 | 0.2646 / 0.4279 / 0.3463 | 0.4620 / 0.1960 / 0.3290 | 13.13 | 3466.7 |
| RobustMPC | 1200/1200 | 0.7907 / 0.6448 / 0.7177 | 0.3490 / 0.4173 / 0.3831 | 0.4417 / 0.2275 / 0.3346 | 12.46 | 3469.4 |

Gap ML - Fugu |dSSIM| +0.0562 dB = rung-mix +0.1777 (316%) + switch -0.1214 (-216%).
Fugu's dB per Yin: gap 0.0562 dB at ML - Fugu Yin +495.4 -> 1.13e-04 dB per Yin point (Fugu is smoother by 0.0562 dB while 495 Yin lower).
Offline re-pick bound (ML, one/two-segment excursions removed): |dSSIM| 0.7315 -> 0.7116 (-0.0198 dB, 35% of the Fugu gap); Yin bitrate term +35.8; switches/session 3.64 -> 2.35. Efficiency 1.98e+07 dB per Yin (vs Fugu 1.13e-04; ratio 174718023902.7x).
#7: decisions taken while an earlier index's replacement copy was in flight: 1534 of 60000 (2.56%); windows with any: 332 / 1200.
