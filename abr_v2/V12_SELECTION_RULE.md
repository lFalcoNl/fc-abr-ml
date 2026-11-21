# V12 selection rule: test-pool scoring 1 of at most 3

Committed BEFORE the candidate below is scored on the frozen GPS test pool. Nothing in this file
may change after that scoring. Physics: real-time playback (32d6758). Split for every training and
selection decision: ABR_REAL_SPLIT=expanded_norway plus synthetic train / val seeds.

## Candidate (chosen on validation, confirmed on fresh synthetic data)

**FC-ABR v12 "arbiter"**: a learned switch that, every segment, plays the proposal of one of six
competitors (bola with an 11 s target, robustmpc, ewma, pensieve_v12, pensieve_v11, fcabr_v11),
chosen from the causal feature window, the six proposals, and the outlook of a learned throughput
forecaster (quantiles + collapse hazard). Imitation of a 15-segment fork-and-score label, DAgger
round 2 of 4 (`scripts_train_arbiter.py`, HORIZON=15, TB=0.5).

Why this one (all validation or fresh data, never test):
* Validation (91 sessions): 1.119 pooled vs retrained Pensieve 1.063; real -0.275 vs -0.350.
* Fresh synthetic seeds 101..137 (80 sessions used for no decision): +13.7% over the retrained
  Pensieve (55/80, p 0.029), +34% over BOLA, +37% over RobustMPC (evidence/v12/fresh_synthetic_*).
* Alternatives scored on validation and NOT taken: forecast-then-plan (0.861), our DAgger recipe
  retrained (1.001), round ensembles (1.027), RL fine-tune of the switch (unstable 0.09 to 1.135).

Checkpoints (sha256; artifacts/ is gitignored, these pin the bytes):
| file | sha256 |
|---|---|
| artifacts/arbiter_v12c_h15_fc/arbiter_r2.pt | 661ec74ac10ededf21eacf63d58699351f5e47dc51be913378832387d3b8be7c |
| artifacts/v12_forecast/forecaster.pt | b09f4f10fda1f390259c80910c144c395f8f432696fc2c7713f4aeb140e0d3b2 |
| artifacts/v12_forecast/hazard_0.35.pt | 9f6eb328cb4e198e015d36c2480945fe6fe97683ff06654c6803d1ce39cc79f6 |
| artifacts/v12_forecast/hazard_0.5.pt | 8db3a8bb76a9e6151c0321a6c5158ea984be498e2852ae9eaba18769cd5f4866 |
| artifacts/v12_baselines/pensieve.pt (Pensieve v12, seed 123) | 652f51bfa12ead6fe238545d18826a195116621de96bac6f4def1bc8a2d3ef5d |
| artifacts/v12_baselines/comyco.pt | b549d58b4b97237a3a4256d160e3fe18c96b183dcc58247180118179ead95ff2 |
| artifacts/v11_baselines/pensieve_s123.pt (Pensieve v11) | b82979ddb676dffa634eedd4d5275a77d88806e24b75946c697bd05d0e29f7b8 |
| artifacts/v11/seed7/model.pt (fcabr_v11, an expert) | 26b858c9f6684d8dcec73f3fa589a7107920b9955bd9373703f9ec1dfd840a7a |
| evidence/gps_scenarios/scenarios.json | 69c29e794882e411a8cfccb049856c803d8ed467b3d19bf9a2b7249168fbfacd |

## Test and baselines

* Test: the frozen GPS pool (eb0711a), the 178 windows the loader produces (5 of 183 do not exist
  in its timeline), and the 10 GPS scenarios inside it. Scored ONCE with
  `scripts_eval_arbiter.py artifacts/arbiter_v12c_h15_fc 2 gps evidence/v12/test_scoring_1.json`
  (env: ARBITER_FC=artifacts/v12_forecast, ARBITER_EXPERTS as above).
* Baselines: ewma, bola (11 s target), robustmpc, fcabr_safe, pensieve_v12, pensieve_v11, comyco_v12.

## Win definition (fixed)

* Primary metric: faithful linear QoE (mu = 16, startup priced), mean over the three networks
  (3G Norway, 4G Belgium, 5G Ireland) weighted equally.
* WIN if the candidate's primary metric is above every baseline's AND its advantage over the BEST
  baseline (by the primary metric) is significant: one-sample t-test over recording clusters
  (pieces `_pN` of one 5G session = one cluster) of the equal-network-weighted per-cluster
  difference, BH-FDR adjusted over the 7 baselines, p_adj < 0.05.
* Secondary (reported, not part of the win): pooled mean, per-network means, the 10-scenario
  table, share of sessions with a stall, rebuffer ratio, mu re-scoring at 4.3 / 16 / 50.
* Any other outcome is reported as a tie or a loss. This is scoring 1 of 3.
