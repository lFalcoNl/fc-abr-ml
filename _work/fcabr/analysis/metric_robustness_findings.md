# Metric robustness: is FC-ABR's browser position an artifact of the linear metric under-weighting stalls?

Pre-registration: `_work/preregistration/p9_metric_robustness.md`. Data: decisive held-out browser
campaign, 6 controllers x 10 scenarios x reserved seeds {13,37,71,91}, n=40 sessions/controller.
Committed scorer's `linear_qoe` reused verbatim (mu=4.3 and mu=16 reproduce the published numbers).
Result JSON: `metric_robustness.json`.

## The objection tested
"Linear QoE with a fixed weight is not stall-aware; weight stalls realistically and FC-ABR wins."

## Linear QoE vs the stall weight mu (browser)

| controller | mu=4.3 | mu=16 | mu=30 | mu=40 |
|---|---:|---:|---:|---:|
| pensieve_trained | 6.24 | 5.12 | 3.78 | 2.82 |
| bola_enhanced | 4.33 | 4.21 | 4.08 | 3.98 |
| advanced_full | 4.23 | 4.17 | 4.09 | 4.04 |
| **fcabr** | 3.94 | 3.88 | 3.80 | 3.75 |
| robust_mpc | 4.03 | 3.55 | 2.97 | 2.55 |
| ewma_throughput | 2.47 | 2.24 | 1.97 | 1.78 |

Smallest mu at which FC-ABR overtakes each competitor:
- vs Pensieve (SOTA learned): **mu >= 30**
- vs RobustMPC: mu >= 8
- vs EWMA: mu >= 4.3 (all mu)
- vs **BOLA: never** (mu <= 40)
- vs **advanced_full: never** (mu <= 40)

## Parameter-free stall metrics (lower is better)

| controller | rebuffer ratio | stalls/min | total stall s |
|---|---:|---:|---:|
| advanced_full | 0.0056 | 0.062 | 0.65 |
| **fcabr** | 0.0055 | 0.075 | 0.64 |
| bola_enhanced | 0.0095 | 0.237 | 1.15 |
| ewma | 0.0194 | 0.263 | 2.32 |
| robust_mpc | 0.0420 | 0.787 | 4.98 |
| pensieve | 0.1128 | 1.450 | 11.52 |

## The honest finding (the objection does NOT hold against the real competitors)

1. Making the metric stall-aware lifts FC-ABR over the STALL-PRONE controllers: it beats Pensieve at
   mu >= 30 (matching the paper's mu*_browser about 30), RobustMPC at mu >= 8, EWMA everywhere.
2. It does NOT lift FC-ABR over the STALL-SAFE controllers: BOLA and advanced_full beat FC-ABR on
   linear QoE at EVERY mu up to 40, because they achieve essentially the same safety (rebuffer ratio
   0.0095 and 0.0056 vs FC-ABR 0.0055) at HIGHER bitrate. No stall weighting flips that; a heavier
   stall penalty hurts them almost as little as it hurts FC-ABR.
3. On the parameter-free stall metrics, FC-ABR is among the safest but NOT uniquely: advanced_full
   ties it (rebuffer ratio 0.0056 vs 0.0055, and fewer events 0.062 vs 0.075/min).

Conclusion: FC-ABR's browser position is NOT an artifact of the metric under-weighting stalls. The
real bottleneck is FC-ABR's over-conservatism: it carries the LOWEST bitrate (3.38 Mb/s) while being
no safer than the hand-tuned heuristic advanced_full. Against the SOTA LEARNED baseline (Pensieve) the
stall-aware view does strengthen the case (FC-ABR wins for mu >= 30, and wins in the simulator for
mu >= 11). Against the stall-safe baselines the differentiator is the formal guarantee, exactly as
Section 6.4 already argues, not empirical QoE.

## What this legitimately supports in the paper
- Keep the primary linear QoE (supervisor mandate) and ADD this sweep as a disclosed sensitivity: it
  shows the FC-ABR-over-Pensieve result is robust across the whole stall-weight range from mu about 30,
  and it honestly shows FC-ABR does not overtake the stall-safe heuristics at any weight.
- It refutes, in advance, a reviewer who would suspect the linear metric is rigged for or against
  FC-ABR. The ranking's mu-dependence is fully characterized.

## What it does NOT support (do not claim)
- "Under a stall-aware metric FC-ABR wins" as an unqualified statement. It beats Pensieve, not BOLA or
  advanced_full. Reporting only the Pensieve crossover would be cherry-picking.
