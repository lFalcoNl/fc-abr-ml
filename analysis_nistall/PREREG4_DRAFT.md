> **EXPLORATORY, NOT EVIDENCE.** PREREG3-era Puffer dev numbers: about 20 candidates were scored on these same 1500 dev windows (selection-biased), under physics v3 with the defects of AUDIT_2026-10-16.md (RTT counted twice, oracle first decision, near-future RTT, unequal size information). Superseded by PREREG4.

# PREREG4 (DRAFT, not approved, nothing scored under it): "QoE non-inferior, significantly fewer stalls"

Written 2026-10-16 at FalcoN's request, AFTER reading committed PREREG3 dev rows (analysis_nistall/
reality_check.md, operating_curve.md). No parity candidate has been scored under this claim; no test data
read. Becomes binding only when FalcoN approves it and it is hashed with its code.

## Claim
One frozen ML operating point, 5 seeds, under information parity (planning with NOMINAL segment sizes, the
pre-measurement first decision delegated to the tuned MPC baseline's planner: PREREG3 audit), is
1. non-inferior on linear QoE (faithful, mu 16, startup priced) to the comparator: one-sided clustered
   bootstrap, H1: mean(ML - comparator) > -margin, margin = 2% of |comparator pooled mean QoE| (the
   project's existing DELTA_NI, PREREG section 7; fixed here, not tuned), p < alpha; AND
2. significantly better on each of the 5 stall metrics: rebuffer time (excl. startup), rebuffer ratio,
   stall count, longest stall, stalled-session share (one-sided clustered bootstrap, BH across the 5,
   p < alpha); AND
3. startup delay non-inferior (PREREG3 metric 14 rule).
alpha 0.05. Recording/session-clustered paired bootstrap, 10,000 resamples. All other metrics reported.

## Comparator (owner must choose ONE before any parity scoring)
* (a) the protocol's best baseline = highest pooled linear QoE on the split (tuned MPC on Puffer dev); or
* (b) every baseline whose pooled QoE is within the margin of the best (on Puffer dev: only MPC), or
* (c) every baseline, including BOLA (lowest stalls of the non-degenerate baselines).
Committed dev evidence (real-size planners, so descriptive only): (a) holds for P1..P8; (c) fails for
P1..P8 against BOLA on all 5 stall metrics.

## Procedure
1. Dev (Puffer dev, 1500 windows): parity versions of the riskctl family across its caution range (P1's
   and P7's settings, plus more conservative clean_z / stall_z / terminal / onset-cost points), 5 seeds,
   ML rows only (baseline rows are deterministic and reused from the committed PREREG3 dev runs at the same
   tuned parameters). The operating point = the most QoE-favourable point that passes 1 to 3 on dev.
2. Test: one sealed run on held-out data. Puffer test days are reserved by PREREG3's single run; using them
   here consumes that run (owner decision). Alternative: the Malaysian reserve (40 windows; small, low power).
