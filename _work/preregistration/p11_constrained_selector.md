# Pre-registration: FC-ABR 2.0 experiment U2, constrained learned in-set selector
Date 2026-07-24. Declared BEFORE building. Plan: _work/FC_ABR_2.0_PLAN.md item U2.

## Hypothesis
Replacing greedy-top-rung selection inside the certified-safe set with a LEARNED selector that optimizes
QoE (quality + smoothness + buffer health) raises held-out QoE at equal safety, because greedy-top
over-switches and fails to bank buffer against future safe-set collapse. The safety guarantee is preserved
by construction: the selector's action is hard-masked to the certified-safe set, so the certificate (the
safety object) stays NON-learned and non-overfittable; only in-set quality selection becomes learned.

## Method
- Target signal: a CERTIFIED-DP, the exact clairvoyant QoE-optimal schedule restricted at every step to
  the certified-safe set (soft certificate, delta = 0.2). This is the best achievable in-set policy WITH
  future knowledge; the learned selector imitates it from CAUSAL features only. The gap it closes is the
  value lost by not seeing the future.
- Selector: a small MLP mapping causal features (buffer, LCB, last quality, precursor telemetry, safe-set
  top/bottom) to a rung, output hard-masked to the certified-safe set. Trained by supervised imitation of
  the certified-DP action on TRAINING traces (seeds 7, 42, 123) only.
- Baseline: greedy-top within the identical certified-safe set (current FC-ABR in-set rule).

## Gate (held-out seed 999, unseen offsets, n = 40, committed linear QoE)
- PRIMARY: learned selector QoE@16 > greedy-top QoE@16 at rebuffer <= greedy-top's (equal-or-better
  safety). Target margin: at least +0.1 QoE@16, material vs the soft-certificate-alone gain (+0.096).
- SAFETY INVARIANT: certificate-violation rate unchanged (the mask guarantees action in safe set; verify
  empirically it is identical to greedy-top's).
- ANTI-OVERFIT: the selector is trained ONLY on {7, 42, 123}; gated on 999; the eight evaluation seeds
  {8,29,47,61,13,37,71,91} are NEVER touched. If the selector beats greedy on 999, that is held-out
  generalization off the training seeds; report the train-vs-999 gap.

## KILL (pre-committed)
If the learned selector does NOT beat greedy-top on held-out 999 at equal safety, greedy-top is already
in-set optimal; report the honest negative, do NOT adopt U2, keep the greedy rule, and the 2.0 gain is the
soft certificate alone. No repeated architecture search to force a win (max 2 selector configs).

## Honesty / tradeoff disclosure (must travel with any adopted U2)
Adopting U2 trades the paper's current "no learned selector, non-overfittable" property for higher QoE.
The disclosure: the SAFETY certificate remains non-learned and non-overfittable; the LEARNED object is
only the in-set quality selector, whose held-out generalization (train {7,42,123} -> gate 999) is the
evidence it is not eval-fit. Report the exact split.

## Outcomes (both reportable)
- A: learned selector beats greedy on 999 at equal safety -> U2 adopted, "constrained RL under an online
  conformal certificate" becomes a headline ML contribution; escalate to browser.
- B: no held-out gain -> greedy-top is in-set optimal; honest negative; ship soft certificate alone.
