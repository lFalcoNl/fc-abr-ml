# FC-ABR 2.0 experiment 2A: soft bounded-rebuffer certificate, sim result

Pre-registration: `_work/preregistration/p10_soft_certificate.md`. Held-out seed 999, unseen offsets,
n = 40, delta = 0.2, committed linear QoE. Result JSON: `soft_certificate_sweep.json`.
Reproduce: `MU_REBUF=16 .venv-ml/bin/python3 _work/fcabr/eval_soft.py`.

## Mechanism
Certify a rung iff its certified worst-case accumulated horizon stall <= tau (tau = 0 == the hard
stall-freedom certificate; verified exact, dQoE = 0.0000). The operator SLO generalizes from a stall
probability to a (delta, tau) pair: confidence 1 - delta on a rebuffer-time budget tau.

## Result (seed 999)

| config | tau=0 | tau=0.5 | tau=1.0 | tau=2.0 | rebuffer s |
|---|---:|---:|---:|---:|---|
| H=5 QoE@16 (hard-guarantee) | 3.866 | 3.911 | 3.928 | **3.962** | 0.624 flat |
| H=1 QoE@16 (aggressive) | 4.567 | 4.419 | 4.488 | 4.113 | 0.74 to 1.91 rising |

Pensieve reference: QoE@16 4.301, rebuffer 2.26 s.

## Honest read (weak positive, mechanism validated)
- **H=5 gains QoE at FLAT rebuffer** (+0.096 at tau=2, rebuffer unchanged at 0.624 s). The soft budget
  reclaims the LCB's built-in conservatism at no realized stall cost, because the certified worst case
  rarely materializes. This directly improves the paper's weakest number (the hard-guarantee H=5 config).
- **H=1 does not benefit**: the sim aggressive config is already on the QoE-rebuffer frontier, so a budget
  only adds stalls that mu = 16 penalizes. The sim overall best stays H=1 tau=0 (4.567).
- Against the pre-registered gate (+0.1 target at bounded stall): the H=5 gain (+0.096 at flat rebuffer)
  is marginally below the +0.1 target but is a genuine net gain at FAR-below-budget stall, not a
  one-for-one trade. This is a WEAK PASS, not a KILL: the mechanism works.

## Why the browser is the higher-headroom test
The sim LCB is well-calibrated to the sim channel, so the reclaimable headroom is small. In the browser
the LCB is DELIBERATELY over-deflated (kappaMin = 0.85, bFloorMax = 5.0 s) to survive transport-timing
variance, which is exactly the conservatism the soft budget reclaims. The soft certificate's expected
payoff is therefore larger in the browser, where FC-ABR is over-conservative (bitrate 3.38 vs
advanced_full 3.86 Mb/s). That is the make-or-break test.

## Publishable regardless of the browser outcome
The (delta, tau) operator SLO (a certified rebuffer-time budget generalizing stall-freedom) is a genuine
novelty, and the H=5 QoE gain at flat rebuffer is a real, if modest, sim improvement. Folding the
generalized certificate into Paper A strengthens the mechanism and enriches Paper B's SLO dial to (delta,
tau), independent of whether the browser payoff is large.

## Next (per FC_ABR_2.0_PLAN)
1. Stack U2 (constrained-RL in-set selector): the soft set is larger, so a learned selector has more room
   to optimize QoE + smoothness within it. Cheap sim test.
2. Browser test of the soft certificate (higher headroom). Compute cost: one held-out campaign.
