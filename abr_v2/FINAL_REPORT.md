# FC-ABR v12: final report (honest stop)

3 October 2026. Ending: **DONE (honest stop)** under AUTONOMOUS_GOAL.md. No candidate beat the best
baseline on the frozen GPS test pool. Test-pool scorings used: **1 of 3**.

## 1. The most important finding: the simulator was wrong, and is now fixed (32d6758)

The abr_v2 simulator never waited when the buffer was full. It downloaded the next segment at once,
discarded the overflow and still counted the segment as played, so wall-clock time advanced only by
download time. A low-bitrate controller "played" a 236 s video in 25 to 64 s of trace and never
reached the outages later in the recording (v11 and Pensieve on the Oslo metro: 64 s, BOLA 323 s).
Pensieve's released environment waits at its buffer threshold; ours did not.

Consequences:
* Every result from the July rebuild (9b9f6a4) to v11, the GPS scores of 4be1739, and the numbers in
  both paper drafts were computed in broken physics. They must not be cited.
  `ABR_LEGACY_NO_WAIT=1` reproduces them exactly, for the record.
* The learned controllers had learned to exploit the bug. Claims such as "the learned controller
  stalls least" and "perfect survival in the metro tunnel" were artifacts: in real-time physics
  the learned controllers stall in MORE sessions (36 to 38%) than RobustMPC (16%) or BOLA (21%).
* BOLA's Lyapunov target had been calibrated to the broken physics (top rung only at a full 15 s
  buffer, never reached at a decision once the player waits). It was re-selected on validation
  (11 s), which made BOLA a much stronger and fairer baseline (acf5878).

## 2. What was tried (validation or fresh data only, unless marked TEST)

| step | idea | key number | outcome |
|---|---|---|---|
| 1 | re-score everything in the fixed physics | all scores drop; BOLA most (calibration) | BOLA re-tuned on validation |
| 2 | retrain Pensieve (3 seeds) and Comyco | Pensieve seed 123 val 1.063, plateaued | released |
| 3 | perfect competitor switch (uses the future) | val 1.914 vs best expert 1.024 | headroom exists |
| 4c | GPS route map predicts fades | AUC 0.734 vs gate 0.80 | dropped (gate fixed in advance) |
| 4b | forecast-then-plan (learned quantiles + planner) | val 0.861 | below; not advanced |
| 4a | learned competitor switch (imitation) | val up to 1.119; fresh synthetic +13.7% (p 0.029) | candidate |
| 4a | our DAgger recipe retrained | val 1.001 | below Pensieve |
| 4a | RL fine-tune of the switch | val unstable 0.09 to 1.135 | not taken |
| TEST 1 | the switch on the frozen GPS pool | 5.804 vs Pensieve v11 6.016 (p_adj 0.004) | **not a win** |

## 3. Test result (scoring 1, rule e51e0a2)

Primary metric: faithful QoE, mu = 16, three networks weighted equally; 178 windows, 39 clusters.

| controller | primary | 3G Norway | 4G Belgium | 5G Ireland | sessions with a stall |
|---|---|---|---|---|---|
| pensieve_v11 | **6.016** | -1.278 | 12.035 | 7.292 | 37.6% |
| arbiter (ours) | 5.804 | -1.358 | 11.723 | 7.047 | 37.6% |
| pensieve_v12 | 5.658 | -1.367 | 11.684 | 6.656 | 36.0% |
| bola (11 s) | 5.557 | -1.915 | 11.011 | 7.575 | 21.3% |
| ewma | 5.224 | -3.570 | 11.580 | 7.662 | 29.8% |
| robustmpc | 5.214 | -2.160 | 10.711 | 7.090 | 16.3% |
| comyco_v12 | 5.106 | -1.446 | 11.671 | 5.092 | 44.4% |
| fcabr_safe | 4.962 | -2.966 | 11.062 | 6.789 | 30.3% |

Ours vs each baseline (clustered, BH): significantly WORSE than pensieve_v11 (-4.8%, 5/39, p_adj
0.004); significantly BETTER than robustmpc (+11.5%, p_adj 0.039); ties with the rest.
Full tables, the 10 scenarios and the mu sweep: evidence/v12/test_scoring_1_report.txt.

## 4. Why it stopped here

* Validation does not represent the test pool. The pool is 76% Irish 5G; no 5G session exists in
  training or validation (all 21 are test). Validation ranked the retrained Pensieve and our switch
  above the old Pensieve; the test reversed that. Another candidate chosen on the same validation
  would be close to a coin flip on test, and each scoring spends test credibility.
* The only "fixes" visible in the test result (for example defaulting to Pensieve v11) would be
  choices informed by test data, which the rules forbid.
* Prediction-based ideas hit the data limit again: GPS maps add information (+0.12 AUC) but miss
  the pre-set gate; healthy-link collapses at segment scale are rare (111 in ~24 h of travel).

## 5. What a reader can and cannot claim

Can claim:
* A methodological finding: trace-driven ABR simulators without a wait at a full buffer let
  cautious controllers skip outages, inflate learned-controller results and invert stall
  rankings. Measured here; fixed; legacy switch kept for reproduction.
* In real-time physics, our learned switch significantly beats RobustMPC on real held-out traces
  (+11.5%) and ties BOLA, EWMA and a retrained Pensieve; on fresh synthetic sessions it beats the
  retrained Pensieve (+13.7%, p 0.029).

Cannot claim:
* A win over the best baseline on real traces (it is significantly below Pensieve v11).
* Anything from the pre-32d6758 results, including both current paper drafts.

## 6. What would unlock real progress (user decisions)

1. **5G training data** (Lumos5G, IEEE DataPort login), so validation covers the network that
   dominates the test pool. Then a new split and selection rule committed before scoring;
   2 test scorings remain under the current rule.
2. Decide whether the paper becomes the methodological contribution (section 5) plus the honest
   comparison, which is publishable now, or waits for 1.
3. Rerun the browser (real-player) campaign before any real-player claim.
