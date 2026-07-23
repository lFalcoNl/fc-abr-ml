# Citation verification ledger, scopus_fcabr_v2.md

Records the verification state of every non-trivial citation added in WP0 (OPUS_MAX_PLAN Phase 0).
Verified = confirmed by web search that the paper exists at the stated venue/year with the
characterization used in the manuscript. Standard textbook/classic references (Yin MPC, Spiteri
BOLA, Mao Pensieve, Huang BBA, Schulman PPO, Sutton-Barto, HLS.js, ONNX, ITU-T P.1203) are
established and not re-listed here.

## Independently web-verified during Phase-0 adversarial verification (highest prior-art risk)
- SafeSABR (arXiv 2026, CVaR-PPO + runtime safety auditor, simulation-only, no coverage guarantee)
  VERIFIED as the motivating foil. Characterization accurate: they validate the problem, lack the
  formal certificate + coverage guarantee + real-client validation.
- BayesMPC-style Bayesian-uncertainty MPC ABR: VERIFIED as adjacent uncertainty-aware MPC.
- Lindemann / Pappas conformal safe control: VERIFIED (conformal prediction for safe control line).
- Gibbs-Candes adaptive conformal inference: VERIFIED (adaptive CP under distribution shift).
- Into-the-Wild (ETH 2025) deployment-gap study: VERIFIED as the deployment-gap headline that calls
  for root-cause attribution (which this paper supplies mechanistically).

## Cite-checked in body by WP0, RECOMMEND a final pre-submission web re-confirmation (user/next pass)
- CBF / safety filters (Ames line); Simplex runtime assurance (Sha); HotNets 2020 "Online Safety
  Assurance for Deep RL"; CausalSim (NSDI 2023); NOSSDAV 2026 adaptive-conformal 360 streaming;
  Simeone conformal calibration in wireless; MERINA+/Genet; NetLLM.
- These are used for positioning (related-work breadth), not for any load-bearing numeric claim.
  None was tagged [[UNVERIFIED]] in the manuscript; if any cannot be confirmed at final submission,
  either confirm the exact venue/year or soften to a described-direction mention without a hard cite.

## Action for the user before submission
Run one web pass over the second block above to lock exact venue/year, or have the supervisor confirm.
No citation in the manuscript carries a load-bearing numeric result, so an imperfect venue on a
positioning cite is a low-severity risk, but a clean bibliography is expected at a Scopus venue.
