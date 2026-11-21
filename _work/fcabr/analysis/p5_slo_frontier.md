# P5: delta/H as an operator SLO dial -- certified service-tier frontier (sim part)

Date: 2026-07-23. OPUS_MAX_PLAN section 2, item P5 (simulation part). Pre-registration:
`_work/preregistration/p5_slo_frontier.md` (written and saved BEFORE any run; grid, locked browser deltas,
metrics and gate all fixed there in advance). Script: `analysis/p5_slo_frontier.py`. Machine results:
`analysis/results/p5_slo_frontier.json`. No frozen directory is written.

## What this is

The FC-ABR certificate has exactly two risk knobs: the miscoverage target `delta` (the one-sided CQR level
of the throughput lower bound) and the certificate horizon `H` (how many future segments the never-stall
guarantee must cover). P5 characterizes the (delta, H) plane as an operator SLO dial and reads off a
certified service-tier catalog. `delta` retargets the SINGLE trained precursor QuantileMLP head via the
conformal offset `Q = cqr_lower_offset(model, scaler, Xcal, ycal, delta)` -- no retrain, no gradient step,
only the conformal quantile moves. This is the published FC-ABR mechanism and the one P1's corollary
(below) is stated for.

Mechanism note (reconciled in the pre-registration, section 0): the task named `knobsweep.py`, whose PoC-1
LCB is a raw empirical quantile with NO trained head and NO coverage guarantee. The phrase "delta retargets
the trained head without retrain" describes only the PoC-2 precursor CQR head, so the certified catalog is
built on that head. `knobsweep.py` was still run verbatim as a cross-check (last section); it is not the
catalog basis.

## Seed discipline and harness anchor

Held-out read: seed 999 (a train seed the LCB was NEVER fit or calibrated on), unseen offsets
[17, 41, 73, 101], n = 40 episodes/cell, env seed 4242, byte-identical to Pensieve's own final gate. CQR
calibration on seed {123} only; the eight evaluation seeds are unloadable. Harness sanity: reproduced
Pensieve QoE@4.3 = 5.182200 vs the recorded gate 5.182200 -> MATCH (identical to the digit).

## GATE RESULT: PASS

Coverage-validity gate (the only hard gate, pre-declared): empirical certificate violation rate <= delta at
EVERY (delta, H) cell on held-out seed 999. Result: PASS at all 30 cells for the precursor head AND at all
30 cells for the throughput-only head. No cell was dropped or excluded. Full tables below.

## Reference policies (held-out seed 999, n=40)

| policy      | QoE@16 | QoE@4.3 | rebuf s | Mb/s | egress GB |
|-------------|-------:|--------:|--------:|-----:|----------:|
| Pensieve    |  4.301 |   5.182 |    2.26 | 6.54 |    0.1009 |
| BOLA        |  1.721 |   3.987 |    5.81 | 6.82 |    0.1053 |
| RobustMPC   |  1.797 |   3.653 |    4.76 | 4.98 |    0.0770 |

`QoE@16` uses the stall weight mu = R_max = 16 Mb/s (the max ladder rung; the primary metric per the
safety-layer ablation, which showed mu=4.3 ranks a 29 s staller first). `QoE@4.3` is the paper linear
reference. Egress GB = actual delivered chunk bytes per session (the real cloud egress unit).

## Full sim frontier: precursor CQR head (delta x H, max_up=7, window=8)

n=40/cell. `viol` = empirical mid-play certificate violation rate (must be <= delta). `cov` = marginal LCB
coverage P(realized goodput >= LCB). `hcov` = horizon-min coverage P(min over next H >= LCB). `Q16/GB` =
QoE@16 per delivered GB (cloud-economics lens). `valid` = viol <= delta.

| delta | H | QoE@16 | QoE@4.3 | rebuf s | Mb/s | egress GB | Q16/GB | viol   | cov   | hcov  | valid |
|------:|--:|-------:|--------:|--------:|-----:|----------:|-------:|-------:|------:|------:|:-----:|
| 0.01  | 1 |  4.481 |   4.753 |    0.70 | 6.02 |     0.093 | 48.20  | 0.0009 | 0.993 | 0.993 | OK |
| 0.01  | 2 |  4.168 |   4.412 |    0.62 | 5.47 |     0.084 | 49.37  | 0.0000 | 0.993 | 0.986 | OK |
| 0.01  | 3 |  4.006 |   4.249 |    0.62 | 5.20 |     0.080 | 49.87  | 0.0000 | 0.994 | 0.982 | OK |
| 0.01  | 5 |  3.585 |   3.829 |    0.62 | 4.71 |     0.073 | 49.22  | 0.0000 | 0.995 | 0.970 | OK |
| 0.01  | 8 |  1.457 |   1.701 |    0.62 | 2.02 |     0.032 | 46.22  | 0.0000 | 1.000 | 0.996 | OK |
| 0.02  | 1 |  4.530 |   4.801 |    0.70 | 6.06 |     0.094 | 48.44  | 0.0009 | 0.987 | 0.987 | OK |
| 0.02  | 2 |  4.224 |   4.468 |    0.62 | 5.57 |     0.086 | 49.14  | 0.0000 | 0.986 | 0.979 | OK |
| 0.02  | 3 |  4.060 |   4.303 |    0.62 | 5.26 |     0.081 | 49.91  | 0.0000 | 0.988 | 0.966 | OK |
| 0.02  | 5 |  3.706 |   3.949 |    0.62 | 4.83 |     0.075 | 49.61  | 0.0000 | 0.990 | 0.955 | OK |
| 0.02  | 8 |  1.934 |   2.177 |    0.62 | 2.48 |     0.039 | 50.13  | 0.0000 | 1.000 | 0.988 | OK |
| 0.05  | 1 |  4.473 |   4.813 |    0.87 | 6.08 |     0.094 | 47.64  | 0.0043 | 0.969 | 0.969 | OK |
| 0.05  | 2 |  4.227 |   4.470 |    0.62 | 5.59 |     0.086 | 48.95  | 0.0000 | 0.964 | 0.947 | OK |
| 0.05  | 3 |  4.081 |   4.324 |    0.62 | 5.29 |     0.082 | 49.97  | 0.0000 | 0.971 | 0.943 | OK |
| 0.05  | 5 |  3.764 |   4.008 |    0.62 | 4.91 |     0.076 | 49.60  | 0.0000 | 0.985 | 0.935 | OK |
| 0.05  | 8 |  2.498 |   2.742 |    0.62 | 3.16 |     0.049 | 51.00  | 0.0000 | 1.000 | 0.967 | OK |
| 0.10  | 1 |  4.524 |   4.832 |    0.79 | 6.09 |     0.094 | 48.09  | 0.0069 | 0.935 | 0.935 | OK |
| 0.10  | 2 |  4.261 |   4.504 |    0.62 | 5.62 |     0.087 | 49.12  | 0.0000 | 0.936 | 0.909 | OK |
| 0.10  | 3 |  4.144 |   4.387 |    0.62 | 5.33 |     0.082 | 50.31  | 0.0000 | 0.932 | 0.881 | OK |
| 0.10  | 5 |  3.805 |   4.049 |    0.62 | 4.94 |     0.076 | 49.83  | 0.0000 | 0.962 | 0.868 | OK |
| 0.10  | 8 |  2.923 |   3.166 |    0.62 | 3.87 |     0.060 | 48.78  | 0.0000 | 1.000 | 0.934 | OK |
| 0.20  | 1 |  4.511 |   4.897 |    0.99 | 6.20 |     0.096 | 47.18  | 0.0129 | 0.847 | 0.847 | OK |
| 0.20  | 2 |  4.369 |   4.612 |    0.62 | 5.71 |     0.088 | 49.56  | 0.0000 | 0.877 | 0.832 | OK |
| 0.20  | 3 |  4.180 |   4.423 |    0.62 | 5.39 |     0.083 | 50.24  | 0.0000 | 0.887 | 0.806 | OK |
| 0.20  | 5 |  3.853 |   4.096 |    0.62 | 5.02 |     0.078 | 49.71  | 0.0000 | 0.900 | 0.768 | OK |
| 0.20  | 8 |  3.502 |   3.745 |    0.62 | 4.53 |     0.070 | 49.95  | 0.0000 | 0.990 | 0.821 | OK |
| 0.30  | 1 |  3.974 |   4.812 |    2.15 | 6.34 |     0.098 | 40.64  | 0.0440 | 0.754 | 0.754 | OK |
| 0.30  | 2 |  4.462 |   4.714 |    0.64 | 5.79 |     0.089 | 49.87  | 0.0026 | 0.804 | 0.745 | OK |
| 0.30  | 3 |  4.243 |   4.486 |    0.62 | 5.46 |     0.084 | 50.32  | 0.0000 | 0.835 | 0.722 | OK |
| 0.30  | 5 |  3.920 |   4.163 |    0.62 | 5.07 |     0.078 | 49.99  | 0.0000 | 0.864 | 0.688 | OK |
| 0.30  | 8 |  3.657 |   3.901 |    0.62 | 4.72 |     0.073 | 50.15  | 0.0000 | 0.956 | 0.700 | OK |

## Throughput-only head (ablation, same grid): also coverage-valid everywhere

The certificate is sound on throughput-only telemetry too (Pensieve information tier). Every cell passes the
coverage-validity gate; the precursor head buys higher bitrate at matched soundness (the cross-layer
information gain, quantified in poc2). Compact view (viol / marginal cov / QoE@16 / Mb/s):

| delta\\H | H1 | H2 | H3 | H5 | H8 |
|--------:|:--:|:--:|:--:|:--:|:--:|
| 0.01 viol | 0.0017 | 0.0009 | 0.0000 | 0.0000 | 0.0000 |
| 0.10 viol | 0.0078 | 0.0009 | 0.0009 | 0.0009 | 0.0000 |
| 0.30 viol | 0.0517 | 0.0026 | 0.0009 | 0.0009 | 0.0009 |
| 0.10 cov  | 0.929  | 0.935  | 0.937  | 0.958  | 0.998  |
| 0.10 Mb/s | 5.93   | 5.22   | 4.84   | 4.47   | 3.64   |

All 30 thr-only cells report `valid = OK` (viol <= delta). Full numbers in the JSON (`frontier_thr`).

## Frontier shape verdict: MONOTONE and COVERAGE-VALID

Measured against the pre-declared expectation:

1. Coverage validity holds at every one of the 30 cells for BOTH heads (viol <= delta), with wide margin at
   H >= 2 (violation rate is 0.0000 to 0.0026 for every multi-step cell). The dial is honored.
2. Violation rate is weakly monotone INCREASING in delta at each H (e.g. H=1: 0.0009, 0.0009, 0.0043,
   0.0069, 0.0129, 0.0440) and weakly DECREASING in H at each delta. The stall-risk budget behaves as a
   budget: looser delta spends more risk, longer H spends less.
3. Delivered bitrate and egress GB are weakly monotone: increasing in delta, decreasing in H (looser budget
   and shorter guarantee both let the certificate admit higher rungs). Egress spans 0.032 GB (delta=0.01,
   H=8, deepest guarantee) to 0.098 GB (delta=0.30, H=1, most aggressive) versus Pensieve 0.101 GB.
4. QoE@16 is a tradeoff OUTCOME, not required to be monotone, and is unimodal: it peaks at short-horizon
   moderate-delta cells and falls off at both extremes -- when delta is so loose the certificate lets a real
   stall through (delta=0.30, H=1: rebuf 2.15 s, QoE@16 3.974) and when H is so long that bitrate collapses
   (delta=0.01, H=8: 2.02 Mb/s, QoE@16 1.457). No degeneracy: the cells are well separated.

No KILL triggered (the grid is neither non-monotone in the budget sense nor degenerate). Per the
pre-registered conclusion line: the sim dial is monotone and coverage-valid; the browser floor is the
Phase-2 question (P1's calib2 finding is that real-transport variance forces certificate conservatism, so
whether the three tiers stay separated in the real client is exactly what the reserved-seed browser arm
tests, not something the sim can answer).

## Certified service-tier catalog

Guarantee statement (P1 corollary, the SLO dial): under exchangeability of the calibration and test
residuals, delta is an operator-tunable per-session stall-risk budget. For any rung the online certificate
admits, P(a stall occurs within the next H segments | that rung is certified) <= delta (union of the
throughput-LCB miscoverage and the RTT-upper-bound miscoverage). The frontier above is the empirical check
of that statement: measured violation rate <= delta at every operating point.

Tiers are read at the multi-step guarantee horizon H = 5, max_up = 3 (the published guarantee config, the
one the browser port would ship), sim projection on seed 999:

| tier     | delta | stall-risk budget | QoE@16 | rebuf s | Mb/s | egress GB | egress vs Pensieve | measured viol |
|----------|------:|-------------------|-------:|--------:|-----:|----------:|-------------------:|--------------:|
| premium  | 0.05  | <= 5% per session |  3.777 |    0.62 | 4.82 |     0.074 | -26.3%             | 0.0000        |
| standard | 0.10  | <= 10% per session|  3.819 |    0.62 | 4.84 |     0.075 | -25.7%             | 0.0000        |
| free     | 0.30  | <= 30% per session|  3.932 |    0.62 | 4.98 |     0.077 | -23.7%             | 0.0000        |

Reading of the catalog (honest): in simulation at the H=5 guarantee horizon all three tiers deliver the same
strong stall outcome (0.62 s, 73% below Pensieve's 2.26 s) and 24-27% lower cloud egress than Pensieve, with
the measured violation rate pinned at 0.000 (well inside every budget). The tiers separate mainly on
delivered bitrate/egress, not on realized stalls, because at H=5 the sim's disruptions are anticipated early
enough that even the free budget rarely needs to spend its risk. The QoE@16 of the guarantee-horizon tiers
sits BELOW Pensieve's 4.301 (the certificate declines the stall-for-bitrate trades Pensieve takes); that is
the priced cost of the guarantee, consistent with poc2, and it is NOT framed as a QoE win. The aggressive
short-horizon cells in the frontier table (H=1, H=2) do exceed Pensieve's QoE@16, which reproduces the known
sim crossover at mu ~ 11-12, but the SHIPPABLE guaranteed tiers are the H=5 rows above.

The distinguishing, defensible P5 result is: a single trained head exposes a distribution-free per-session
stall-risk budget as an operator dial whose promised coverage is empirically honored at every setting, and
tightening that budget is a measured 24-27% cloud-egress saving at equal (near-zero) stall risk relative to
the trained SOTA policy. That is a cloud-delivery lens no safe-ABR paper reports.

## LOCKED browser deltas for Phase-2 (frozen by the pre-registration, NOT run here)

Reserved browser seeds {13, 37, 71, 91}, certificate horizon H = 5, max_up = 3, only delta varies:

- premium  tier: delta = 0.05
- standard tier: delta = 0.10
- free     tier: delta = 0.30

These three values are frozen and must not change after this sim frontier is seen. The browser arm is a
later Phase-2 item; its job is to test whether the three tiers stay coverage-valid and separated once real
transport-timing variance is in the loop (the P1 conservatism question).

## PoC-1 cross-check (why the catalog uses the trained CQR head)

`knobsweep.py` verbatim (PoC-1 empirical-quantile LCB, calibration seeds {7,42,123}, n=50/config) confirms
the pre-declared reason the catalog is NOT built on the raw quantile: its marginal coverage falls well short
of the nominal 1-delta target. At delta=0.1 the empirical-quantile LCB reaches coverage 0.786 (config A,
target 0.90) and only reaches low violation by cranking an ad-hoc multiplicative margin down to 0.4-0.6
(configs C/D/F/G), which is hand-conservatism, not a calibrated dial. The precursor CQR head, by contrast,
delivers coverage at or above 1-delta directly from the delta knob (frontier above: delta=0.1, H=5 gives
coverage 0.962 and violation 0.000). The distribution-free conformal calibration is what makes delta a
meaningful SLO budget rather than a quantile index. Cross-check output: `knobsweep_results.json`.

## Reproduce

```
OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 TORCH_NUM_THREADS=2 \
  .venv-ml/bin/python3 _work/fcabr/analysis/p5_slo_frontier.py   # writes analysis/results/p5_slo_frontier.json
OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 TORCH_NUM_THREADS=2 \
  .venv-ml/bin/python3 _work/fcabr/knobsweep.py                  # PoC-1 cross-check
```
