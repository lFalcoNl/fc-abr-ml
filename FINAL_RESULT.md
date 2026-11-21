# Final result (PREREG4): a learned ABR controller beats the best-QoE methods on QoE and on every stall metric, in a pre-registered single sealed test

Status: **PASSED.** Sealed test run once, 2026-10-17 (`pipeline/TEST_LOOKS.jsonl`, result commit `f117f49`, tag `prereg4-sealed-test-pass`). Evidence manifest: `pipeline/PREREG4_MANIFEST.json`. Reproduction: `pipeline/REPRODUCE_PREREG4.md`.

## Headline claim (exactly what was tested, and nothing more)

On 3,000 held-out Puffer fixed-broadband sessions from 2022-06-01 to 07, in simulation, the learned controller RC-ABR 5 (candidate c2, 5 training seeds) was tested against each of the three highest-QoE baselines:
- TTP-MPC, a simulator-faithful approximation of Puffer's Fugu;
- Pensieve retrained on Puffer;
- MPC.

Against each of them it was:
1. **QoE non-inferior, and in fact higher**: linear QoE, mu = 16, startup priced;
2. **significantly better on all 5 stall metrics**: rebuffer time, rebuffer ratio, stall count, longest stall, share of sessions with a stall;
3. **startup non-inferior, and in fact faster.**

Every component passed at alpha 0.05 with p = 0.0001, under two bootstrap seeds (4000 main, 4001 confirm).

The claim is **against the best-QoE baselines**. It is **not** "fewer stalls than every baseline": BOLA stalls less (see Caveats).

## Sealed-test results (3,000 windows, 2,109 sessions; ML = per-window mean over 5 seeds)

**Means:**

| controller | linear QoE | rebuffer s | rebuffer ratio | stall count | longest stall s | sessions stalled | bitrate Mb/s | switches | startup s |
|---|---|---|---|---|---|---|---|---|---|
| **RC-ABR 5 (c2)** | **12.956** | **0.143** | **0.0006** | **0.074** | **0.074** | **3.3%** | 13.61 | 3.19 | **0.38** |
| TTP-MPC (Fugu approx.), B\* | 12.798 | 0.194 | 0.0009 | 0.118 | 0.117 | 6.3% | 13.98 | 4.22 | 1.48 |
| MPC | 12.724 | 0.286 | 0.0013 | 0.249 | 0.162 | 10.8% | 13.81 | 5.15 | 1.13 |
| Pensieve (retrained on Puffer) | 12.601 | 0.466 | 0.0022 | 0.439 | 0.164 | 8.0% | 13.47 | 4.50 | 0.49 |
| BOLA (secondary, not a comparator) | 12.265 | 0.119 | 0.0005 | 0.054 | 0.056 | 2.0% | 12.87 | 4.06 | 0.38 |

Seed spread of the ML: QoE 12.948 to 12.962; rebuffer 0.142 to 0.144 s; stalled 3.2 to 3.4%.

**Claim tests**: ML minus comparator in the good direction, 95% recording-clustered bootstrap CI, one-sided p (seed 4000; seed 4001 identical to 3 decimals, `both_seeds.txt`):

| vs | QoE (NI margin) | rebuffer s | rebuffer ratio | stall count | longest stall s | stalled share | startup s (NI margin 0.25) |
|---|---|---|---|---|---|---|---|
| **TTP-MPC** | +0.158 [0.133, 0.183] (−0.256) | −0.051 [0.027, 0.077] | −0.0003 [0.0001, 0.0004] | −0.043 [0.031, 0.056] | −0.043 [0.023, 0.064] | −3.0 pts [2.2, 3.8] | −1.11 [1.06, 1.15] |
| **Pensieve-Puffer** | +0.355 [0.310, 0.401] (−0.252) | −0.323 [0.236, 0.420] | −0.0015 [0.0011, 0.0020] | −0.365 [0.266, 0.471] | −0.090 [0.069, 0.113] | −4.8 pts [3.8, 5.8] | −0.11 [0.10, 0.11] |
| **MPC** | +0.232 [0.207, 0.257] (−0.255) | −0.142 [0.112, 0.174] | −0.0007 [0.0006, 0.0009] | −0.175 [0.147, 0.203] | −0.088 [0.067, 0.110] | −7.5 pts [6.3, 8.7] | −0.75 [0.73, 0.78] |

All p = 0.0001 (the bootstrap floor, 1/10,001). The two pre-identified weak links against TTP-MPC held:
- rebuffer time: −0.051 s, i.e. −26% (it was −0.040 on dev-confirm);
- longest stall: −0.043 s, i.e. −37% (it was −0.029 on dev-confirm).

**The same claim on the earlier sets** (identical code, same frozen comparators):

| set | windows | vs TTP-MPC QoE | rebuffer | longest stall | stalled share | result |
|---|---|---|---|---|---|---|
| dev-select (selection set) | 1,500 | +0.230 | −0.076 s | −0.053 s | −3.5 pts | PASS |
| dev-confirm (first look) | 1,500 | +0.243 | −0.040 s | −0.029 s | −3.3 pts | PASS |
| **sealed test (single run)** | **3,000** | **+0.158** | **−0.051 s** | **−0.043 s** | **−3.0 pts** | **PASS** |

## Method in brief

1. **Pre-registration.**
   - `pipeline/PREREG4.md` was committed before any code or score.
   - Every amendment was logged before the result it could affect: P2-1, P3-1, P4-1 (`LEDGER4.jsonl`).
   - Code is hashed in `PREREG4.lock`; the gate runner refuses to run on a mismatch.
   - One dev-confirm look and one sealed test were logged and committed before they ran.
2. **Data.** Puffer public release, disjoint by date:
   - train 2022-01-01 to 14;
   - dev 2022-03-01 to 07, split into dev-select (positions 0 to 1499) and dev-confirm (1500 to 2999, never scored before the look);
   - test 2022-06-01 to 07, downloaded only by the sealed runner.

   Windows are 240 s, ordered by sha256 hash.
3. **Simulator physics v4**, the audit fixes (`analysis_nistall/AUDIT_2026-10-16.md`):
   - The request round trip is removed from the Puffer capacity trace, because the simulator charges it once per request (it was counted twice).
   - The first segment is fetched at the lowest rung without consulting any policy (before, the first decision saw the true capacity).
   - Policies see the RTT of the last completed download (before, the RTT of the upcoming one).
   - Trace wraparound and the download cap are counted and reported (0 capped downloads; 0.04 s wrapped per session).
   - Abandonment rule A1 (dash.js semantics) applies identically to every controller.
4. **Fair baselines.**
   - Every size-aware controller (MPC, RobustMPC, TTP-MPC, Pensieve, the ML) gets the same real next-segment sizes.
   - Every learned baseline was trained on the same Puffer TRAIN days as the ML.
   - Every baseline was tuned on dev-select over a pre-registered grid by pooled QoE. FESTIVE's efficiency term was corrected to the paper (P3-1).
   - The comparator was chosen by rule: the highest-QoE primary baseline plus everything within 2%. Any dropped baseline within 2% was added back, which is how MPC entered.
5. **The controller** (`abr_v2/src/abr/policy/rcabr.py`):
   - a learned quantile forecaster of future capacity (an MLP with pinball loss, causal goodput inputs, one DAgger round, validation on held-out windows);
   - a chance-constrained MPC: expected linear QoE over the forecast scenarios, subject to no stall on the 10%-quantile capacity curve, using real segment sizes;
   - the lowest rung until playback starts.

   The 65-setting controller of earlier studies was replaced. A training-side ablation removed every optional setting: online risk control, terminal value, stall-onset cost, clean-session cap.
6. **Statistics.**
   - Recording-clustered paired bootstrap, 10,000 resamples, one-sided tests.
   - The claim is an intersection-union test: every component against every comparator must pass at alpha 0.05, which controls the error rate without multiplicity adjustment (Berger 1982).
7. **Selection bias.** Two candidates were built. Three runs were scored on dev-select (c1 without abandonment, c1 with it, c2). c2 differs from c1 by one setting, adopted on TRAIN data by a rule committed before its result. One of the three permitted dev-confirm looks was used.

## Caveats, stated openly

1. **BOLA stalls less than the ML** on all 5 stall metrics on the test:
   - rebuffer 0.119 vs 0.143 s;
   - sessions stalled 2.0% vs 3.3%.

   BOLA's QoE is 0.69 lower, and BOLA is not in the comparator set (it is not within 2% of the best QoE). The result is an operating-curve one: a new highest-QoE point that also stalls less than every baseline at or near that QoE. It is not "fewest stalls overall".
2. **TTP-MPC is an approximation of Fugu, not Fugu.**
   - It is reimplemented from the paper.
   - It lacks the TCP-state inputs (cwnd, bytes in flight, delivery rate) that the simulator cannot provide.
   - It optimises the linear-QoE terms, not SSIM.
   - Deployed Fugu may be stronger at anticipation.
3. **Simulation, one domain.**
   - The results are trace-driven simulation on Puffer fixed-broadband sessions.
   - They are not a deployment, and not mobile networks.
   - No browser port of this controller exists yet.
4. **Absolute stall levels on the test are small.**
   - The June test windows are benign: TTP-MPC stalls in 6.3% of sessions, for 0.19 s on average.
   - The relative reductions vs TTP-MPC (rebuffer −26%, longest stall −37%, stalled sessions −48%) are large.
   - The absolute savings are about 0.05 s of rebuffering per 200 s session. Dev-select stalls were about 5× higher in absolute terms.
5. **"Safety-certified" does not describe this candidate.**
   - The ablation removed the online risk control, so c2 is chance-constrained (a fixed forecast quantile), with no stall-rate certificate.
   - Its forecaster is calibrated on held-out training windows, but that is not a guarantee.
6. **The QoE metric is linear QoE with mu = 16 and startup priced.** The other PREREG3 metrics (log QoE, HD QoE, P.1203, switches) are not part of the PREREG4 claim. They are in the committed rows.
