# Pre-registered protocol: v2.2 five-seed campaign (written BEFORE any training run)

## Objective
A genuinely better model on the calm-link scenarios (the diagnosed quantile-head under-fit), evaluated
under a stronger, seed-averaged headline.

## Model change (train-side only)
Multi-quantile throughput head: the predictor learns THREE lower quantiles jointly (pinball at
tau = 0.1, 0.2, 0.3; predictor head 7 -> 9 dims), a standard multi-task calibration improvement over a
single-tau head; the runtime consumes the quantile matching the deployed delta, conformalized online
exactly as before. Training data doubled again (variants = 16, about 110k labeled decisions). Everything
else unchanged.

## Seeds
Five training seeds: {42, 123, 7, 271, 828}. All hyperparameters (epoch, veto threshold, max_up, delta)
selected per seed on the VALIDATION suite only.

## Headline (fixed now)
The FIVE-SEED AVERAGE on the frozen held-out suite (10 scenarios x 8 eval seeds), against EVERY tested
algorithm (Pensieve, Comyco-style IL, RobustMPC, EWMA, BOLA, certificate-only). Per scenario, a WIN is
counted when the five-seed mean QoE at mu = 16 exceeds the baseline's; the target is at least 8/10
versus every baseline (fiber is a proven exact ceiling versus RobustMPC: the oracle itself only ties, so
9/10 is the physical maximum there). Aggregate paired statistics are reported for the five-seed mean
trajectory and per seed.

## Honesty rules
Eval seeds and scenarios untouched; no selection on held-out numbers; all five held-out evaluations run
once, after all selection is frozen; every prior held-out look remains disclosed in the papers.
