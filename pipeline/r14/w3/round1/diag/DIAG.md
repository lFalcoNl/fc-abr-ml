# Step A: why does RC-ABR 10 (r11c seed 0) stay below the top rung? (even pilot windows 0..199, real media)

Windows 100 (even positions among pilot 0..199), playing decisions 9700 (startup-fill decisions have no scores and are rung 0).
- ML below top: 350/9700 = 0.036; BOLA below top at the same segment index: 0.047
- Decisions with next-10-s mean trace throughput > 2x top bitrate (11804 kb/s): 8893/9700
- ... of which ML below top: 31 = 0.003; BOLA below top: 0.004

## Blocker of the top rung, ML-below-top decisions with fast link (exclusive, in this order)

| blocker | n | share |
|---|---|---|
| dp:stall_weight | 14 | 0.452 |
| stall_price | 13 | 0.419 |
| chance_constraint+other | 3 | 0.097 |
| dp:other(value of top still lower) | 1 | 0.032 |

Same, all ML-below-top decisions (any link):

| blocker | n | share |
|---|---|---|
| dp:stall_weight | 276 | 0.789 |
| chance_constraint+other | 49 | 0.140 |
| stall_price | 21 | 0.060 |
| dp:other(value of top still lower) | 4 | 0.011 |

Non-exclusive: share of fast-link below-top decisions where removing ONE thing would make the top rung the argmax

| counterfactual | share flips to top |
|---|---|
| nochance | 0.000 |
| noprice | 0.419 |
| nolow | 0.000 |
| nofilt_noprice | 0.419 |
| nofilt_price | 0.000 |
| mu0 | 0.516 |
| mu0_nofilt | 0.613 |
| sw0 | 0.097 |
| sw0_nofilt | 0.097 |
| cap30 | 0.000 |
| cap30_nofilt | 0.000 |

Filter state of the top rung over fast-link below-top decisions: chance_ok share 0.903; stall-classifier p (cap 1.0, never blocks): median 0.0055, p90 0.0171; price=458*p median 2.50, p90 7.85; value gap (best allowed value - top value) median 3.64

Top rung forecast median download time / segment (s; segment 2 s), fast link: median 0.228, p90 0.696, p99 1.312; share > 1 s: 0.037. Buffer (s) at those decisions: median 31.7, p10 20.4, p90 31.9.

## ML vs BOLA share at top rung by playing-decision index within the fast-link set

| segment index k | n | ML at top | BOLA at top | mean ML rung | mean BOLA rung |
|---|---|---|---|---|---|
| 0-5 | 273 | 0.894 | 0.963 | 6.57 | 6.82 |
| 6-11 | 552 | 1.000 | 0.955 | 7.00 | 6.86 |
| 12-19 | 730 | 1.000 | 1.000 | 7.00 | 7.00 |
| 20-39 | 1827 | 1.000 | 1.000 | 7.00 | 7.00 |
| 40-69 | 2753 | 0.999 | 0.998 | 7.00 | 7.00 |
| 70-99 | 2758 | 1.000 | 1.000 | 7.00 | 7.00 |

Steady state (k >= 20, fast link): ML below top 2/7338 = 0.000; blockers: {'dp:other(value of top still lower)': 1, 'dp:stall_weight': 1}
Rung histogram, fast link, ML: {0: 5, 1: 6, 2: 4, 3: 2, 4: 4, 5: 4, 6: 6, 7: 8862}; BOLA: {0: 3, 1: 6, 2: 3, 3: 4, 4: 8, 5: 9, 6: 7, 7: 8853}

Slow-link (<= 2x top) decisions: 319; of which RCABR10 low-rung cap active on some low rung: 26; chance forbids top: 46

## Input distribution vs the nets' training mu/sd (z = (x-mu)/sd); share |z|>3, mean z; new media vs the old media (same windows, same policy)


### fc (n new 9700, n old 4700); any column |z|>3: new 0.336, old 0.176

| col | meanz new | meanz old | out3 new | out3 old | absmax z new |
|---|---|---|---|---|---|
| lr0 | -0.20 | -0.05 | 0.062 | 0.024 | 13.1 |
| lr1 | -0.20 | -0.05 | 0.065 | 0.023 | 13.6 |
| lr2 | -0.20 | -0.05 | 0.062 | 0.022 | 13.6 |
| lr3 | -0.16 | -0.05 | 0.054 | 0.025 | 9.1 |
| lr4 | -0.13 | -0.04 | 0.051 | 0.026 | 9.4 |
| lr5 | -0.11 | -0.03 | 0.045 | 0.024 | 10.5 |
| lr6 | -0.09 | -0.01 | 0.056 | 0.021 | 10.5 |
| lr7 | -0.07 | 0.01 | 0.060 | 0.024 | 10.3 |
| lsize5 | -0.60 | 0.42 | 0.021 | 0.000 | 3.2 |
| lsize6 | -0.64 | 0.45 | 0.023 | 0.000 | 3.3 |
| spread | 0.18 | 0.04 | 0.064 | 0.038 | 7.3 |
| q10 | -0.86 | -0.15 | 0.124 | 0.025 | 6.2 |
| q50 | 0.05 | -0.08 | 0.046 | 0.023 | 8.9 |
| q90 | -0.06 | -0.09 | 0.028 | 0.013 | 8.3 |
| sdlg | 0.94 | 0.23 | 0.048 | 0.041 | 6.5 |
| ndl | 1.45 | 0.04 | 0.000 | 0.000 | 2.9 |

### ttp (n new 77600, n old 37600); any column |z|>3: new 0.188, old 0.093

| col | meanz new | meanz old | out3 new | out3 old | absmax z new |
|---|---|---|---|---|---|
| lsize_cand | -1.90 | -0.91 | 0.157 | 0.000 | 5.1 |

### d32 (n new 77600, n old 37600); any column |z|>3: new 0.316, old 0.181

| col | meanz new | meanz old | out3 new | out3 old | absmax z new |
|---|---|---|---|---|---|
| lr0 | -0.17 | -0.04 | 0.057 | 0.020 | 12.4 |
| lr1 | -0.17 | -0.03 | 0.061 | 0.019 | 12.9 |
| lr2 | -0.17 | -0.03 | 0.057 | 0.019 | 12.8 |
| lr3 | -0.13 | -0.03 | 0.050 | 0.020 | 8.5 |
| lr4 | -0.10 | -0.02 | 0.046 | 0.021 | 8.8 |
| lr5 | -0.08 | -0.00 | 0.041 | 0.020 | 9.9 |
| lr6 | -0.06 | 0.02 | 0.052 | 0.018 | 9.9 |
| lr7 | -0.05 | 0.03 | 0.054 | 0.021 | 9.7 |
| lsize5 | -0.64 | 0.40 | 0.033 | 0.000 | 3.3 |
| lsize6 | -0.69 | 0.43 | 0.023 | 0.000 | 3.4 |
| spread | 0.10 | -0.03 | 0.052 | 0.035 | 6.9 |
| q10 | -0.80 | -0.09 | 0.116 | 0.024 | 6.1 |
| q50 | 0.06 | -0.08 | 0.044 | 0.023 | 8.8 |
| q90 | -0.09 | -0.12 | 0.027 | 0.012 | 8.2 |
| sdlg | 0.85 | 0.15 | 0.044 | 0.039 | 6.4 |
| ndl | 1.43 | 0.00 | 0.000 | 0.000 | 2.9 |

### d47 (n new 540, n old 3637); any column |z|>3: new 0.489, old 0.279

| col | meanz new | meanz old | out3 new | out3 old | absmax z new |
|---|---|---|---|---|---|
| c1 | 3.70 | -0.04 | 0.315 | 0.018 | 15.9 |
| c2 | 2.98 | 0.16 | 0.307 | 0.002 | 11.5 |
| c6 | -0.56 | -0.10 | 0.065 | 0.027 | 9.4 |
| c7 | -0.49 | -0.10 | 0.044 | 0.021 | 8.6 |
| c8 | -1.50 | 0.06 | 0.269 | 0.011 | 11.6 |
| c9 | -1.41 | 0.05 | 0.263 | 0.013 | 10.6 |
| c10 | 0.48 | 0.13 | 0.048 | 0.019 | 7.3 |
| c11 | -0.42 | -0.06 | 0.043 | 0.021 | 7.6 |
| c12 | -0.09 | 0.02 | 0.046 | 0.024 | 6.0 |
| c13 | 0.06 | 0.04 | 0.031 | 0.021 | 6.3 |
| c17 | -0.29 | -0.05 | 0.037 | 0.019 | 7.0 |
| c18 | -2.51 | -0.16 | 0.300 | 0.001 | 9.7 |
| c29 | -0.92 | 0.08 | 0.020 | 0.000 | 3.1 |
| c30 | -1.03 | 0.08 | 0.050 | 0.000 | 3.3 |
| c31 | -1.11 | 0.10 | 0.046 | 0.000 | 3.6 |
| c32 | -1.18 | 0.14 | 0.035 | 0.000 | 3.8 |
| c33 | -1.29 | 0.16 | 0.028 | 0.059 | 4.1 |
| c34 | -1.55 | 0.22 | 0.030 | 0.029 | 5.0 |
| c35 | -1.09 | 0.18 | 0.000 | 0.003 | 3.0 |
| c37 | 0.48 | 0.13 | 0.048 | 0.019 | 7.3 |
| c41 | -0.25 | -0.12 | 0.046 | 0.025 | 7.6 |
| c44 | 0.37 | 0.04 | 0.059 | 0.031 | 4.2 |
| c46 | 1.39 | -0.02 | 0.000 | 0.000 | 2.9 |

## Where the ML(seed 0)-minus-BOLA nominal-rung bitrate deficit sits (all 10000 decisions of 100 even windows, kb/s per decision; negative = ML lower)

| subset | n | share of decisions | contribution kb/s |
|---|---|---|---|
| startup fill (k=0..2, ML always rung 0: policy not consulted before playback) | 300 | 0.030 | -107.7 |
| playing, fast link, k<12 | 825 | 0.083 | 1.8 |
| playing, fast link, k>=12 | 8068 | 0.807 | 0.7 |
| playing, slow link (<=2x top) | 807 | 0.081 | 33.0 |
| total | 10000 | 1 | -72.2 |
