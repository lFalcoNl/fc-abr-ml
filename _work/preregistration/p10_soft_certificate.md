# Pre-registration: FC-ABR 2.0 experiment 2A, the soft bounded-rebuffer certificate
Date 2026-07-24. Declared BEFORE running. Plan: _work/FC_ABR_2.0_PLAN.md item U1.

## Hypothesis
Generalizing the hard stall-freedom certificate (buffer >= 0) to a soft rebuffer-budget certificate
(certified worst-case horizon stall <= tau) admits higher rungs, raising QoE, while the empirical stall
stays bounded and the coverage guarantee still holds. tau = 0 must reproduce the current FC-ABR exactly.

## Method (sim, no browser, no new seeds)
- Soft certificate: rung r certified iff sum over the horizon of max(0, dl_n - b_n) <= tau, with the same
  worst-case download dl_n = size/bw_LCB + rtt_UB and the same buffer recursion as certificate.py.
- Policy: pick the highest rung whose certified worst-case horizon stall <= tau, same up-cap as FC-ABR.
- Sweep tau in {0.0, 0.25, 0.5, 1.0, 2.0} s, at the anchor delta = 0.2 with H in {1, 5}, on held-out
  seed 999 unseen offsets {17,41,73,101}, n = 40. Committed linear-QoE recomputation at mu = 16 and 4.3.
- Reference: current FC-ABR (tau = 0) and trained Pensieve on the identical episodes.

## Metrics
Per (tau, H): QoE@16, QoE@4.3, mean session rebuffer s, mean bitrate, and the SLOPE of the QoE-rebuffer
frontier (QoE gained per extra rebuffer-second).

## Pre-committed gate (honest)
- SANITY: tau = 0 reproduces the current FC-ABR QoE and rebuffer to within LCB-calibration noise (~0.01).
  If not, the soft certificate is mis-implemented; fix before reading any tau > 0 result.
- SIGNAL (make-or-break for 2A): there exists a tau > 0 at which QoE@16 rises materially above the tau = 0
  FC-ABR (target: at least +0.1 QoE) while the mean session rebuffer stays small (<= ~1.5 s, still far
  below Pensieve's 2.26 s). If such a tau exists, the mechanism has headroom and we escalate to the
  browser (where FC-ABR is over-conservative vs advanced_full).
- KILL: if raising tau only trades QoE for rebuffer one-for-one with no net QoE gain at bounded stall
  (i.e. the sim FC-ABR is already on the QoE-rebuffer Pareto front), report that the soft certificate does
  not open headroom in the sim, and do NOT run the browser campaign; ship the current papers.

## Outcomes (both reportable, pre-committed)
- A: a tau > 0 lifts QoE at bounded stall -> soft certificate is the 2.0 headline; escalate to browser.
- B: no net QoE gain at bounded stall -> honest negative; the hard certificate is already frontier-optimal
  in the sim; the operator (delta, tau) dial is still a modest novelty but not a results improvement.

## Integrity
Seed 999 only (held-out from LCB fit on {123}); eval seeds {8,29,47,61,13,37,71,91} untouched. No metric
shopping (committed linear QoE). Report the full tau sweep, both mu, and any place it does not help.
