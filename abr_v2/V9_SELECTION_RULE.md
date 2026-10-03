# v9 rule, fixed before the sweep runs

v9 = v8's weights, UNCHANGED, with its safety-layer decision knobs re-selected on validation.
No retraining, so v9 is fully reversible: the v8 checkpoint and its committed held-out verdict
(f1b3ea1) stand untouched whatever happens here.

## Why these knobs (diagnosis on validation, scripts_diag_stalls.py)
v8 stalls 59.3 s on synthetic validation against 31.6 s for the retrained Pensieve, and 95% of
it occurs where the realised throughput fell below the bound the certificate used: the bound is
too permissive in fades. Up-switches account for about 1%, and the startup rung for none (v8
starts at 0.48 s, level with BOLA). On real validation v8 stalls 21.3 s against 19.7 s; 58% of
that is at the lowest rung, meaning the buffer was already too low entering a deep fade.

## Grid (every combination; infeasible ones skipped, see below)
| knob | values | v8 has |
|---|---|---|
| delta (conformal miscoverage) | 0.05, 0.10, 0.15, 0.20, 0.25 | 0.25 |
| horizon_budget (delta spent across the H-step premise) | off, on | off |
| stall_veto_threshold (stall-risk head) | 0.30, 0.50, 0.70, 0.95 | 0.95 |
| resid_window | 20, 50 | 50 |
| max_up | 3, 5 | 5 |

Infeasible = the per-bound level needs more residuals than either bound can hold
(min_calibration(bound_delta) > min(resid_window, 50)). Such a bound never calibrates and would
silently run on its fallback, so it is skipped rather than scored.

## Objective and adoption
1. Score = aggregate faithful validation QoE at mu = 16 over all 56 validation episodes, the
   criterion every earlier selection used. Stall reduction is reported, not separately rewarded:
   the corrected QoE already prices it at mu = 16.
2. Ties within 0.01 go to the more conservative configuration, in this order: lower delta,
   horizon budget on, lower veto threshold, lower max_up, shorter resid_window.
3. v9 is adopted ONLY if its validation score beats v8's own configuration by more than 0.01
   AND it reduces total validation stall time. Otherwise no v9 is scored and v8 stands.
4. The choice is committed before any held-out scoring; held-out is then scored once, against
   the six retrained baselines, under the corrected metric with the legacy one alongside.
5. Answered then, as before: a statistically significant win over the best baseline on real
   held-out traces (BH-FDR p < 0.05), or a tie or a loss, stated plainly.

Caveat recorded in advance: selecting the best of about 150 configurations on 56 episodes
inflates the winner's validation score. The held-out result is the only honest measure of it.
