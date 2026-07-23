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
