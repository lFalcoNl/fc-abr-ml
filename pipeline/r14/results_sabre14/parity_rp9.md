# Sabre BOLA-E parity smoke on rp9 (descriptive; LEDGER R14F-dev-sabre-parity, no acceptance rule)

Pin: UMass-LIDS/sabre@09b03bb0f4f90660a2504a6b2fb48d2f06333706 (default variant bolae, defaults in pipeline/comparator_defaults_sabre14.json). Windows (rp9 positions): 150, 233, 402, 450, 479, 750, 1050, 1051, 1165, 1350, 1650, 1950, 2161, 2205, 2250, 2532, 2550, 2802, 2850, 2953 (10 spread over 0..3000, 10 from the hardest capacity ranks 3-40%; not representative).

- windows completed: 20 of 20; Sabre's own sessions: decisions per window 49.0 (mean), Sabre-initiated abandonments 111 in total over 20 windows;
- shadow disagreement (our BOLA port plays, Sabre BOLA-E sees the same states): 772 of 960 decisions = 804.2 per 1000; mean |rung difference| 1.27;

| arm (own sessions, A1 absent: our BOLA under rule A1, Sabre under its own abandonment) | qoe_lin | rebuffer_s | stall_count | bitrate_mbps | abandons |
|---|---|---|---|---|---|
| our BOLA port (comparators8) | 13.026 | 0.017 | 0.050 | 13.621 | 0.350 |
| Sabre BOLA-E (vendored) | 9.612 | 0.000 | 0.000 | 10.915 | 5.550 |

Per window: `results_sabre14/parity_rp9.json` (rungs of both arms, disagreement counts). Nothing here selects a Sabre parameter; the vendored arm is registered if and only if it is in the margin run by 2026-11-04 06:00Z.
