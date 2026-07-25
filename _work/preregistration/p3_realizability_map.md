# Pre-registration: P3 certify-then-replay realizability map (declared BEFORE the run)
Date: 2026-07-23. OPUS_MAX_PLAN item P3.

## Declared scope (no post-hoc selection)
- Exact-DP clairvoyant optima computed for ALL 10 held-out scenarios x seeds {8,29,47,61} (40 pairs).
- Realizability gap Delta(s) = V_sim(s) - V_browser(s) for schedules certified sim-optimal by exact DP.
- Bracket = proof tolerance from --stability (grid vs grid/2). Target bracket <= 0.01 QoE per pair.
- Metric: linear QoE at mu=R_max (committed scorer code path, same as exact_dp.py imports).

## Gate (pre-declared)
- Publish the FULL per-scenario Delta map INCLUDING scenarios where replay does NOT collapse
  (a non-collapse is itself a finding about which dynamics the sim gets right). No cherry-picking.
- Browser replay (Phase 2): per-session integrity contract (schedule followed decision-for-decision,
  manifest-diff verified); discarded sessions counted and reported.

## Kill
- If bracket width cannot reach <= 0.01 QoE on some (scenario,seed) after grid refinement, report the
  achieved bracket and flag the pair (do not drop it).
- If dpReplay integrity fails > 20% of sessions in Phase 2, stop the browser arm and publish the
  open-loop CPU results with the failure analysis.

## Seed discipline
- CPU DP grid on {8,29,47,61}. Training seeds {7,42,123,999} not used here. No calibration on eval seeds.

## Prereg-timing note (added post-hoc for honesty, 2026-07-23)
This prereg's save time coincided with the DP grid's start (same clock second), not clearly before it
(contrast P5 +4 min, P6 +5 min lead). This is disclosed rather than hidden. It carries no soundness
risk here because the P3 gate is NON-adversarial: the deliverable is the full deterministic DP map with
no accept/reject decision to game, and the integrity mechanism is the two-sided certified bracket
(dp_lower <= V_sim, OPT <= dp_upper) reported for every one of the 40 pairs, all published including the
pairs whose bracket exceeds 0.01 (flagged, never dropped). The DP dynamics themselves were not
independently re-derived in the check; correctness rests on those reported brackets.
