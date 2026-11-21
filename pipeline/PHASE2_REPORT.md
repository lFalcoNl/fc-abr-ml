# PREREG4 Phase 2 report: RC-ABR 5 rebuilt, ablated, scored on dev-select (physics v4, no abandonment yet)

> dev-select (1,500 windows) is the selection set: these numbers are not evidence. The evidence is the single dev-confirm look (unscored windows) and, if it passes, the sealed test, both under the confirmatory physics including abandonment rule A1 (Phase 3).

## The rebuilt controller

**Forecaster ensemble f1:** 5 seeds, plus one DAgger round. Validation on held-out whole windows is well calibrated: exceedance 0.050 / 0.100 / 0.500 at tau 0.05 / 0.10 / 0.50.

**Settings search (t2, TRAIN TUNE slice).** The weakest claim component vs TTP-MPC reached t = 5.12. This followed Amendment P2-1: the capped objective of t1/a1 was flat.

**Ablation (a2, TRAIN ABLATE slice), keep rule committed before results:**

| setting | change in objective when removed | keep rule (needs a drop of at least 0.5) |
|---|---|---|
| eta (online risk control) | −0.39 | fails |
| event_w | −0.14 | fails |
| terminal_w | +0.05 | fails |
| horizon | 0 | fails |
| clean_z | 0 | fails |

No setting earned its place. **Candidate c1 is the minimal controller:**
- learned quantile forecaster;
- a fixed 10%-quantile chance constraint;
- expected-QoE MPC (horizon 5) on real segment sizes.

Every one of the 65 settings of the old stack is gone. All settings neutral together, on ABLATE: weakest t 7.15 vs 7.50 with all six settings.

## dev-select results (5 seeds; per-window mean over seeds)

| controller | QoE | rebuffer s | ratio | stall count | longest stall s | stalled | bitrate | switches | startup s |
|---|---|---|---|---|---|---|---|---|---|
| **ML c1** | **11.687** | 1.170 | 0.0040 | 0.339 | 0.409 | 12.7% | 12.77 | 3.63 | 0.91 |
| seeds s0..s4 range | 11.682 to 11.694 | 1.152 to 1.196 | | 0.332 to 0.348 | 0.398 to 0.418 | 12.3 to 13.2% | | | |
| TTP-MPC h5 (B\*) | 11.627 | 1.335 | 0.0048 | 0.466 | 0.520 | 18.2% | 13.10 | 4.17 | 1.67 |
| MPC h5 | 11.370 | 1.905 | 0.0075 | 0.737 | 0.697 | 20.8% | 12.81 | 4.28 | 1.19 |
| dash.js throughput | 11.182 | 1.034 | 0.0034 | 0.283 | 0.289 | 8.3% | 12.48 | 4.53 | 1.52 |
| Pensieve-Puffer | 11.101 | 2.960 | 0.0123 | 1.534 | 0.893 | 22.7% | 12.64 | 3.56 | 0.58 |
| RobustMPC h3 | 11.093 | 0.926 | 0.0028 | 0.243 | 0.247 | 8.9% | 12.26 | 4.00 | 1.40 |
| BOLA | 10.924 | 0.876 | 0.0026 | 0.207 | 0.205 | 6.3% | 11.78 | 4.03 | 0.47 |
| dash.js Dynamic | 10.899 | 0.955 | 0.0030 | 0.245 | 0.232 | 6.3% | 12.09 | 4.08 | 1.42 |

## PREREG4 claim on dev-select vs B\* = TTP-MPC: PASS (all components p = 0.0001)

| component | ML minus TTP-MPC (good direction) | 95% CI |
|---|---|---|
| QoE (non-inferiority boundary −0.233) | +0.059 | [+0.028, +0.089] (superior) |
| rebuffer time | 0.165 s less | [0.092, 0.238] |
| rebuffer ratio | 0.0008 less | [0.0005, 0.0012] |
| stall count | 0.128 fewer | [0.094, 0.162] |
| longest stall | 0.110 s shorter | [0.063, 0.159] |
| stalled sessions | 5.5 points fewer | [4.1, 6.9] |
| startup | 0.76 s shorter | [0.68, 0.82] |

## Plainly: where the ML does NOT dominate

The ML has the highest QoE of the whole roster, and fewer stalls than every QoE-competitive baseline: TTP-MPC, MPC, Pensieve-Puffer.

It does **not** stall less than the conservative baselines: dash.js throughput, RobustMPC, BOLA and dash.js Dynamic. Against each of those, all 5 stall metrics are significantly worse. Those baselines buy their low stalls with 0.5 to 0.8 lower QoE, and the ML beats each of them on QoE.

**The pre-registered claim is against the best-QoE baseline only.** It is not "fewer stalls than every baseline", and no report may phrase it that way. The honest statement is an operating-curve one: a new top-QoE point that also stalls less than every baseline at or near that QoE.

## Direction

Toward an ML win under the fair pipeline, against a stronger comparator than before. Next, Phase 3: abandonment rule A1 for every controller, baselines re-tuned under it, and the comparator re-chosen under the confirmatory physics.
