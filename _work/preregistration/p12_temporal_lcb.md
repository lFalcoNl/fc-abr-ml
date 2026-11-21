# Pre-registration: FC-ABR 2.0 experiment U3, tighter LCB via a temporal model + adaptive conformal
Date 2026-07-24. Declared BEFORE building. Plan: _work/FC_ABR_2.0_PLAN.md item U3.

## Hypothesis
The current LCB is a quantile MLP + one-sided CQR over a telemetry window. Replacing the MLP with a
TEMPORAL model (GRU or tiny Transformer over the window sequence) lowers the throughput-prediction
residual, so the conformal lower bound is TIGHTER at the SAME coverage. Because U2 proved greedy-top
selection is in-set optimal, a tighter LCB (larger safe set) turns DIRECTLY into higher certified rungs,
higher bitrate, and higher QoE at equal safety. The coverage guarantee is preserved by conformal
construction for ANY predictor, so the guarantee is not at risk; only tightness varies.

## Method
- Keep the exact conformal machinery (one-sided CQR, delta = 0.2) and the same window features. Swap only
  the point/quantile predictor: quantile MLP -> a small GRU (1 to 2 layers, <= 64 hidden) over the
  window sequence, or a tiny Transformer if the GRU underperforms (max 2 architectures per KILL).
- Optionally add adaptive conformal inference (Gibbs-Candes) so the offset adapts to local shift; report
  with and without.
- Train the predictor on {7,42,123}, calibrate CQR on {123} exactly as the current LCB. Freeze, then gate.
- Everything downstream unchanged: same certificate, greedy-top selection, same policy.

## Gate (held-out seed 999, unseen offsets, n = 40, committed linear QoE, MU_REBUF = 16)
- GUARANTEE (must hold): empirical LCB coverage on 999 still >= 1 - delta (the conformal promise). If the
  temporal LCB breaks coverage, it is invalid regardless of QoE; reject.
- TIGHTNESS: mean certified top rung and mean bitrate up vs the current LCB.
- PRIMARY: QoE@16 up vs the current LCB at rebuffer <= current (equal-or-better safety). Target +0.1.

## KILL (pre-committed)
If the temporal LCB does NOT raise QoE@16 at held-out at coverage >= 1 - delta and rebuffer <= current,
the current quantile-MLP LCB is already tight; report the honest negative and keep it. Max 2 architectures;
no win-forcing search.

## Integrity
Train {7,42,123}, calibrate {123}, gate 999. Eval seeds {8,29,47,61,13,37,71,91} NEVER loaded. Coverage
reported honestly; a coverage break is a rejection, not something to tune away on the eval set.

## Outcomes (both reportable)
- A: tighter LCB lifts QoE at held-out at kept coverage -> modern predictor is the U3 headline; the sim
  gain plus the browser (over-deflated LCB) headroom become the 2.0 results; escalate to browser.
- B: no held-out gain at kept coverage -> the current LCB is already tight in the sim; honest negative;
  the 2.0 contribution is the soft (delta,tau) certificate + the greedy-optimality proof, and the browser
  remains the place a tighter LCB could still pay off.
