# P7 control: does a Pensieve trained DIRECTLY at mu=16 close FC-ABR's simulator win?

OPUS_MAX_PLAN item P7. Held-out seed 999, unseen offsets {17,41,73,101}. Committed linear-QoE
recomputation (q - mu*rebuf - |dq|). Result JSON: `analysis/p7_control_mu16.json`. Reproduce:
`MU_REBUF=16 .venv-ml/bin/python3 _work/fcabr/p7_control_mu16.py`.

## The confound this closes
FC-ABR wins at the paper's primary metric mu=R_max=16 while the Pensieve baseline (actor.pt) was
TRAINED at mu=4.3. A reviewer can dismiss the win as an artifact of scoring a lenient-weight policy
under a strict weight. P7 removes that confound: it trains a Pensieve DIRECTLY at mu=16 with the exact
recipe that produced actor.pt (updates 5000, lr 3e-4/1e-3, beta 0.5->0.02, reward-scale 10, norm-adv,
grad-clip 10, n-envs 16, best-of-3 over torch seeds {0,1,2}), differing ONLY in MU_REBUF=16, and scores
it on the same held-out episodes. Best-of-3 gives the classic its strongest fair shot (steel-man).

## Parity note (integrity)
A first attempt used a weaker recipe (updates 3000, lr 1e-4, beta 0.20->0.01, single seed); it collapsed
to a 2.3 Mbps conservative policy (QoE 1.62) and would have UNFAIRLY punished the classic. Those
artifacts are quarantined as `INVALID_underparity_*` and the parity fix was pre-registered before the
fair re-run (`_work/preregistration/p7_mu16_pensieve.md`, addendum 2026-07-23). All three fair seeds
converged to entropy ~1.04-1.18 (parity with the mu4.3 baseline's ~1.2) and all three PASS the mu=16
convergence gate (agent 4.50-4.61 reward/chunk vs RobustMPC 2.882, BOLA -1.870). Best-of-3 = seed 1.

## Result: QoE vs mu (held-out seed 999, unseen offsets)

|   mu | fcabr_H1 | fcabr_H5 | pensieve_mu4.3 | pensieve_mu16 |  bola | robust_mpc |
|-----:|---------:|---------:|---------------:|--------------:|------:|-----------:|
|  4.3 |    4.856 |    4.110 |          5.182 |         4.824 | 3.987 |      3.635 |
|  8.0 |    4.764 |    4.033 |          4.903 |         4.587 | 3.270 |      3.084 |
| 12.0 |    4.666 |    3.950 |          4.602 |         4.330 | 2.495 |      2.488 |
| 16.0 |  **4.567** |    3.866 |        **4.301** |       **4.074** | 1.721 |      1.893 |
| 20.0 |    4.468 |    3.783 |          3.999 |         3.817 | 0.946 |      1.297 |

Mean rebuffer s/episode: fcabr_H1 **0.74**, fcabr_H5 **0.62**, pensieve_mu4.3 2.26, pensieve_mu16 1.92,
bola 5.81, robust_mpc 4.47.

## Verdict at the primary metric mu=16
- FC-ABR(H1) **4.567** beats the fairly-trained mu=16 Pensieve **4.074** by **+0.493 (12.1%)** and the
  mu=4.3 Pensieve 4.301 by +0.266 (6.2%), with **~1/3 the rebuffering** of either (0.74 s vs 1.92 / 2.26 s).
  FC-ABR(H1) Pareto-dominates BOTH Pensieve variants in the simulator: higher QoE AND lower rebuffering.
- Training Pensieve directly at mu=16 does NOT rescue it. It actually scores slightly LOWER in linear QoE
  than the mu=4.3 Pensieve at mu=16 (4.074 vs 4.301, delta -0.227): the strict weight buys a small
  rebuffering reduction (2.26 -> 1.92 s) at a larger quality cost, a net linear-QoE loss. End-to-end A2C
  cannot reach the certified policy's quality/stability balance by reweighting the scalar reward.
- **The "wrong training weight" objection is closed:** the best Pensieve at mu=16 is the mu=4.3 variant
  (4.301), and FC-ABR(H1) still beats it. The win is a mechanism advantage, not a metric/training artifact.

## Honest caveats (must travel with this result)
1. **SIMULATOR only.** The decisive browser held-out {13,37,71,91} does NOT reproduce this Pareto win
   (FC-ABR 3.88 vs Pensieve 5.12 QoE; FC-ABR wins on stalls 0.64 s vs 11.52 s). P7 hardens the
   simulator claim's internal validity; it does not touch the sim-to-real gap, which stays the honest
   headline finding.
2. **Only the softer H1 config wins mean QoE.** FC-ABR(H5), the multi-step HARD-guarantee config, scores
   3.866 at mu=16, BELOW both Pensieve variants. The mean-QoE win belongs to the 1-step (H1) certificate;
   the hard-guarantee config trades mean QoE for the stronger guarantee. This is disclosed, not hidden.
3. Best-of-3 applies to the Pensieve baselines (as in the original) but FC-ABR(H1) is a single fixed
   config (delta=0.2, H1, max_up=7) with a once-trained LCB, i.e. the comparison is generous to the
   classic, not to FC-ABR.
4. All FC-ABR numbers here are at the ROBUST delta=0.2 anchor (fcabr_H1 4.567, H5 3.866), matching
   mu16_anchor_delta02.json. The delta=0.3 companion (4.545) is calibration-fragile (loses under P5's
   per-delta recalibration) and is not the headline; see mu16_anchor_delta02.py. Cite ~4.57.
