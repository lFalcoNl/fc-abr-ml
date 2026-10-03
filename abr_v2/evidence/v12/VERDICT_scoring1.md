# V12 test scoring 1 of 3: NOT A WIN (rule: V12_SELECTION_RULE.md, e51e0a2)

Frozen GPS pool, 178 windows, 39 recording clusters; primary metric = faithful QoE (mu 16) with
3G Norway, 4G Belgium and 5G Ireland weighted equally.

| controller | primary | pooled | 3G | 4G | 5G | sessions with a stall |
|---|---|---|---|---|---|---|
| pensieve_v11 (old-physics training) | **6.016** | 6.867 | -1.278 | 12.035 | 7.292 | 37.6% |
| arbiter (candidate) | 5.804 | 6.633 | -1.358 | 11.723 | 7.047 | 37.6% |
| pensieve_v12 (retrained) | 5.658 | 6.331 | -1.367 | 11.684 | 6.656 | 36.0% |
| bola (11 s) | 5.557 | 6.880 | -1.915 | 11.011 | 7.575 | 21.3% |
| ewma | 5.224 | 6.821 | -3.570 | 11.580 | 7.662 | 29.8% |
| robustmpc | 5.214 | 6.447 | -2.160 | 10.711 | 7.090 | 16.3% |
| comyco_v12 | 5.106 | 5.134 | -1.446 | 11.671 | 5.092 | 44.4% |
| fcabr_safe | 4.962 | 6.166 | -2.966 | 11.062 | 6.789 | 30.3% |

Candidate vs best baseline (pensieve_v11): -0.287 (-4.8%), clusters won 5/39, p_adj 0.0038:
significantly WORSE. Significantly better than robustmpc (+11.5%, p_adj 0.039); ties with
bola, ewma, pensieve_v12, comyco_v12, fcabr_safe. Full report: test_scoring_1_report.txt.

Why validation misled: validation (Norway + Belgium, no 5G) ranked pensieve_v12 (1.063) above
pensieve_v11 (1.024) and the arbiter above both; the test pool is 135/178 Irish 5G windows, a
network no model trained on, where pensieve_v11 generalizes best and the switch's choices hurt.
Note the stall column: in real-time physics the LEARNED controllers stall in more sessions than
RobustMPC and BOLA; the old "learned controller stalls least" result was an artifact of the
no-wait simulator bug.
