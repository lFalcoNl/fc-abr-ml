# R16 C4 kill check (LEDGER_C4 line 1 rule; DECISIONS A5). SEL 1200 imod K76, members 0+2, B 10000

Part (i) starving-window stall: MOOT (the sim is not trusted for stalls, DECISIONS ff363cb6). Evaluator for (ii)/(iii): final.

| cell | profile | dVMAF vs c01 | dYin vs c01 | dRebuf vs c01 | other 9 all Holm-rejected | secondary_ok | Thr-rebuffer z (descriptive) |
|---|---|---|---|---|---|---|---|
| c15_rfB4_m0.2 | final | -0.166 | -7.66 | -0.00084 | True | True | 13.51 |
| c16_rfB4_m0 | final | -0.109 | -4.24 | -0.00062 | True | True | 12.11 |
| c15_rfB4_m0.2 | none | -0.149 | -9.53 | -0.00053 | True | True | 8.91 |
| c16_rfB4_m0 | none | -0.100 | -5.05 | -0.00053 | True | True | 9.25 |

## Verdict (final)

- c15_rfB4_m0.2: {'i': 'moot', 'ii_vmaf_kill': True, 'iii_primaries_secondary_kill': False, 'killed': True, 'flag_within_rounding_of_-0.1': False}
- c16_rfB4_m0: {'i': 'moot', 'ii_vmaf_kill': True, 'iii_primaries_secondary_kill': False, 'killed': True, 'flag_within_rounding_of_-0.1': False}

secondary violations (final):
