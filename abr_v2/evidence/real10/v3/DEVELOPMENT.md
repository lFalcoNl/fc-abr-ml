# RC-ABR v3 development log (development pool only; the fresh Irish 4G set is never loaded here)

Every run and every variant tried is listed, including those that lost. Each run's full report is in
dev/<run>/summary.md, the spec in real10_specs/<run>.json.

**Development pool (289 windows, 14 scenarios).** The v1 validation windows (73), the external windows
of the v2 test (126) and the v1 test windows (90). All were already seen by earlier reports, so they
serve only for development. The final test uses the fresh Irish 4G LTE set (fresh/scenarios.md), whose
10 scenarios and levels were fixed from bandwidth alone before any controller ran on them.

**Weak-spot check (scripts_real10_v3.weak_spots).** Against each of the 7 competitors:
* the mean QoE is significantly better (paired t-test, BH), pooled and at every level;
* the ML wins per session (Wilcoxon signed rank, BH, positive median difference), pooled and at every
  level;
* in every scenario with 10 or more sessions, the median session difference is positive;
* in every scenario, the ML's mean is above the best competitor's.

**Secondary check (from d5, scripts_real10_v3.secondary_spots).** Pooled per-session Wilcoxon (BH over
metrics and competitors) on rebuffer seconds, stall events, sessions with a stall, longest stall,
startup, switches, smoothness penalty, oscillations, bitrate, P.1203 O46, QoE mu 50, log QoE and the
QoE with the switch term counted 2 and 4 times.

## Starting point: the v2 test (v2/VERDICTS.md)

v2 beat all 7 on the external test in the mean (H1), but BOLA won more single sessions (81 of 126) and
had a better median there. The v2 controller ("base" below) on the development pool: pooled 3.300,
12/14 scenarios, 12 failed checks (3G scenarios lost per session to BOLA and FESTIVE).

## d1: planner knobs one at a time

Switch weight 2 and 4, end-of-horizon buffer value 0.5/1/2 Mb/s per second, planning stall weight 24
and 32, low-level cell level 8 and 4, step 1. None removed the 3G losses (best: 13/14 scenarios, 1-2
fails); sw4, mu24 and mu32 lost QoE. The low-level cell level had no effect at all.

## d2: more training data (cross-fitted)

A forecaster trained also on the v1 test recordings, scored on the parts it never saw: 2.386 vs 2.410
for base, same 8 fails. **The forecaster is not the bottleneck.**

## Diagnosis (diag/slow_links.md)

On norway_3g at near-full buffer the ML chose a lower rung than BOLA on 58% of segments (mean 0.388 vs
0.600 Mb/s). Cause: the open-loop plan prices the whole horizon against every quantile scenario,
including the 1% fade, although the player re-plans after every segment.

## d3: closed-loop alternatives

* Discounting later stalls (g0.6 to g0.8) and shorter horizons: up to 3.384 pooled but 7-12 fails.
* Scenario-tree recourse (only the first rung common to all scenarios, continuations per group of
  quantile scenarios): 15 groups 3.208 (too optimistic, tail stalls), 5 groups 3.262 with 1 fail,
  3 groups 3.297 with 2 fails. **Recourse fixes the typical 3G session.**
* A closed-loop stochastic DP with independent per-step draws was also built (riskctl3 `dp`); it is as
  optimistic as full recourse and was not pursued.

## d4: recourse only where risk is low

Recourse in the calm and low-level cells, open loop after a stall, at low buffer and on a volatile
link; switch weight in planning. **rec5_cc_sw2: 3.367 pooled, 14/14 scenarios, 0 fails.** Its
secondary metrics still lost: switches and smoothness (to dash.js Throughput, hls.js, FESTIVE,
RobustMPC), longest stall (BOLA), startup (by 0.017 s, to BOLA, BBA-0, FESTIVE).

## d5: secondary weak spots

Anti-oscillation hold, switch weight 3/4, lowest rung during startup, planning stall weight 24, stall
budget 0.02 (no effect: the level never binds), step 1, end buffer value 1 Mb/s per second (tw1).
* tw1 cut switches from 9.6 to 6.0 and rebuffering from 3.47 s to 3.13 s, but lost 3G sessions
  (6 fails): a fixed value per second of buffer outweighs every rung on a 3G link.
* The lowest-rung startup removes the startup gap.

## d6: buffer value relative to the link

terminal_rel: the end buffer is worth rel x min(forecast rate over the horizon, top rung) per second.
With rel 0.2, up-switch hold 2 and the lowest-rung startup (recipe B): rebuffer 3.06 s, stall events
0.664, longest stall 3.31 s, startup 1.977 s; **no stall or startup metric is worse than any
competitor.** 2 fails remain (norway_3g:metro, 14 sessions, and tram, median -0.008, vs BOLA).

## d7, d8: cutting switches further

A dead band (a bonus for keeping the current rung): absolute 0.5/1/2 Mb/s cut switches from 8.0 to
5.1/3.5/2.3 (hls.js 2.2) but produced 4/11/9 fails, all 3G sessions lost to BOLA. A dead band scaled to
the link rate (0.1 to 0.5), optionally only in the calm cell: also 3 to 40 fails. Per scenario, most
ML switches are on 3G between the cheap low rungs, where adapting pays. **No way of reaching the
switch counts of hls.js, FESTIVE or RobustMPC was found that keeps the QoE wins.** Raw switch count is
therefore reported as a trade-off; switches are judged by the QoE with the switch term at weight 1, 2
and 4, where the ML stays far ahead of all 7.

## d9 to d12: fine steps and forecaster seeds

Up-hold 1 (recipe C): 3.383, 1 fail. More recourse groups (15) or switch weight 1.5 then gave 0 fails
on seed 3. On the other forecaster seeds each variant missed one or two per-scenario medians by 0.002
to 0.05 (norway_3g:tram and metro vs BOLA, ireland_5g:static vs hls.js), with every mean, level and
pooled per-session check passed. Single seeds also had slightly more sessions with a stall.

## d13: a forecaster ensemble (recipe E)

E = recipe C with switch weight 1.5, forecaster = quantile average of the 5 onpbig seeds.
**E: 3.344 pooled, 14/14 scenarios, 0 failed QoE checks, and no stall, startup or QoE-variant metric
worse than any competitor**; only switches, smoothness and oscillations (vs the four smooth players)
and bitrate vs BBA-0 (which stalls 53 s per session) remain worse. The leave-one-out 4-member
ensembles: 0 to 1 fail each, all of the noise-level kind above.

## d14: startup on fast links

Without the lowest-rung startup, the 5G-static median vs hls.js recovers, but startup and longest stall
lose to BOLA again (longest stall includes the startup wait). Kept.

## d15: recipe E on 5 independent ensembles

The 4 new ensembles (seeds 5 to 24, trained by v3_train_ens_a/_b on the TRAIN windows only) with
recipe E: pooled 3.306 to 3.329 (E 3.344), every mean, level and pooled per-session check passed on
every ensemble. Remaining fails: per-scenario medians on norway_3g:metro (14 sessions; 6 or 7 of 14
won) and tram (51 to 53 of 107 won) vs BOLA, between -0.012 and -0.003, i.e. ties; and two scenario
means (norway_3g:train for g1, -1.832 vs BOLA -1.670; norway_3g:car, 3 sessions, 0.581 vs 0.588 for
g3). No stall or startup metric worse than any competitor on any ensemble. The fresh test set has no
3G link. Further tuning on this pool would select on noise, so recipe E is locked as it is.

## Chosen recipe (E)

PlanCellRiskMPC (riskctl3) on the v2 risk control, with recourse 5 groups in the calm and low-level
cells, switch weight 1.5, up-switch hold 1, end buffer value 0.2 x link rate, lowest rung until
playback starts; forecaster: the 5-seed onpbig ensemble. For the multi-seed final test, 4 more
ensembles of 5 independently trained forecasters (seeds 5 to 24, same recipe) are trained on the v1
TRAIN windows only (real10_specs/v3_train_ens_a.json, _b.json).
