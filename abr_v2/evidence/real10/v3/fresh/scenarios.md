# Fresh final-test scenarios (bandwidth only; fixed before any controller ran on them)

Irish 4G LTE dataset (Raca et al., MMSys 2018; Zenodo 1219679, CC BY 4.0), zip sha256 45e95f8a6934da230067803983b45b20e5dfb0179431d43902c8193db770e6bd. Scenario = mobility mode x operator. Levels by the v1 rule: mean rank of outage share, CoV and minus median; 2 easiest easy, 5 hardest hard, 3 middle medium.

| scenario | level | recordings | windows | outage share (< 300 kbit/s) | CoV | median kbit/s | index |
|---|---|---|---|---|---|---|---|
| ireland_4g:static_B | easy | 3 | 8 | 0.000 | 0.44 | 37348 | 0.00 |
| ireland_4g:pedestrian_B | easy | 5 | 18 | 0.003 | 0.65 | 15579 | 1.67 |
| ireland_4g:bus_B | medium | 7 | 12 | 0.002 | 0.89 | 10116 | 2.33 |
| ireland_4g:car_B | medium | 12 | 75 | 0.014 | 0.86 | 16899 | 2.33 |
| ireland_4g:car_A | medium | 41 | 236 | 0.046 | 1.03 | 7582 | 4.67 |
| ireland_4g:bus_A | hard | 7 | 17 | 0.032 | 1.18 | 5659 | 5.33 |
| ireland_4g:static_A | hard | 11 | 50 | 0.010 | 1.69 | 2561 | 6.67 |
| ireland_4g:train_B | hard | 7 | 18 | 0.062 | 1.15 | 3634 | 6.67 |
| ireland_4g:pedestrian_A | hard | 26 | 114 | 0.076 | 1.19 | 5077 | 7.00 |
| ireland_4g:train_A | hard | 12 | 42 | 0.129 | 1.78 | 4126 | 8.33 |
