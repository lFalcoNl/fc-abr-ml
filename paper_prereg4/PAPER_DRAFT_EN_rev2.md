# A Chance-Constrained Learned ABR Controller That Stalls Less Than Fugu-Style, MPC and Pensieve Baselines: A Pre-Registered, Five-Seed Sealed-Test Evaluation

*Draft for an English-language Scopus venue. Author: P. Makohon (affiliation, ORCID and e-mail to be added). Status: revision 3, 2026-10-18. The confirmatory results are those of the fifth pre-registration (`pipeline/PREREG5.md`, lock `47af1145`), with the single sealed test run on 2026-10-18 (`pipeline/p4_runs/p5/test5_c2r/`). Every number comes from committed code and files. Tables are built by `pipeline/report5.py`. The owner's original draft is `PAPER_DRAFT_EN.md`, unchanged.*

## Abstract

Adaptive bitrate (ABR) controllers trade video quality against playback stalls. Learned controllers are often reported to win on an aggregate quality-of-experience (QoE) score that hides this trade-off, against baselines that are tuned or informed differently.

We present RC-ABR, a learned controller with two parts:
- a quantile forecaster of future link capacity, trained on Puffer traces;
- a chance-constrained model-predictive planner. It maximizes expected QoE among plans that do not stall on the forecast's 10% quantile.

We evaluated the frozen controller under a pre-registered protocol against three strong comparators:
- a simulator-faithful approximation of Puffer's Fugu (TTP-MPC);
- MPC;
- Pensieve retrained on Puffer.

Every comparator had the same startup rule as RC-ABR. The protocol required one look at fresh confirmation days and then a single sealed test on 3,000 held-out Puffer windows (2,242 recordings, September 2022). The claim was fixed before any look. It is tiered and had to hold for the five-seed mean and for each of the five training seeds on its own (126 one-sided tests, an intersection-union test):
- QoE superior to MPC and to Pensieve, and non-inferior to TTP-MPC;
- all five stall metrics superior to all three;
- startup non-inferior.

Every test passed on the sealed test, with p at or near the bootstrap floor, and under a second bootstrap seed. Against the Fugu approximation, RC-ABR:
- rebuffered 39% less;
- had a 38% shorter longest stall;
- stalled in 2.5% of sessions against 5.2%;
- had a QoE 0.063 lower, within the 2% non-inferiority margin.

Against MPC and Pensieve, it was better on QoE (+0.149 and +0.264) and stalled in 2.5% of sessions against 9.3% and 7.0%.

We do not claim higher QoE than the Fugu approximation. A buffer-based controller (BOLA) stalls less than RC-ABR, at much lower QoE.

## 1. Introduction

**The problem.** HTTP adaptive streaming players choose a bitrate for every segment. Choosing high improves picture quality but risks emptying the buffer, and a stall is the single most damaging event for viewer engagement [Dobrian et al. 2011]. Controllers differ in how they form this trade-off:
- rate-based controllers follow a throughput estimate;
- buffer-based controllers map buffer level to bitrate [Huang et al. 2014; Spiteri et al. 2016];
- control-theoretic controllers plan over a horizon [Yin et al. 2015];
- learned controllers are trained by reinforcement learning [Mao et al. 2017] or in situ on real traffic [Yan et al. 2020].

**Why many reported wins are fragile.** They are measured as a single scalar QoE score. They are evaluated on the traces used for development. They compare against baselines that are weakened, mis-tuned, or given less information or different rules than the proposed method. Our own earlier evaluation illustrates the last point (section 6.4): RC-ABR's QoE lead over MPC and the Fugu approximation came from a startup rule they did not have. Once the rule was equalized, that lead disappeared against the Fugu approximation.

**Contributions:**
1. **A compact learned controller (RC-ABR).** A quantile capacity forecaster feeds a chance-constrained MPC. The design was reduced by a training-side ablation, from a 65-setting heuristic stack to one structural rule.
2. **Three simulator defects that bias trace-driven ABR evaluation, and their fixes.** Each is pinned by a regression test:
   - double-counted round-trip time;
   - an oracle first decision;
   - a near-future RTT observation.
3. **A pre-registered, five-seed evaluation** with:
   - equal information and equal startup rules for all comparators;
   - a tiered claim fixed before any look;
   - one look at fresh confirmation days;
   - a single sealed test on further fresh days.
4. **A sealed-test result**, stated as registered: significantly fewer stalls of every kind than the Fugu approximation, MPC and Pensieve; higher QoE than MPC and Pensieve; QoE non-inferior (and slightly lower) relative to the Fugu approximation. We also say plainly where RC-ABR does not dominate.

## 2. Related work

- **Throughput-, buffer- and control-based ABR.** FESTIVE [Jiang et al. 2012] combines a harmonic-mean throughput estimate with gradual switching. BBA [Huang et al. 2014] and BOLA [Spiteri et al. 2016] use the buffer as the primary signal; BOLA is the default buffer rule of the dash.js reference player. MPC and RobustMPC [Yin et al. 2015] optimize a linear QoE over a horizon on a throughput forecast. Oboe [Akhtar et al. 2018] tunes such controllers to network conditions.
- **Learned ABR.** Pensieve [Mao et al. 2017] trains an actor-critic policy [Mnih et al. 2016] in simulation. Comyco [Huang et al. 2019] uses imitation learning. Fugu [Yan et al. 2020] learns a transmission-time predictor in situ on the Puffer platform and plans with stochastic MPC; it was deployed on Puffer and evaluated in a randomized trial.
- **Where RC-ABR sits.** It is closest to Fugu: a learned predictor inside a planner. It differs in three ways:
  - it predicts quantiles of future capacity rather than per-chunk transmission-time distributions;
  - it plans under a chance constraint [Charnes and Cooper 1959] rather than over the expected objective alone;
  - it is evaluated under pre-registration [Nosek et al. 2018].

## 3. Simulator audit: three defects that bias ABR comparisons

We use a chunk-level, tick-accurate trace-driven simulator. The ladder is 0.2 to 16 Mb/s in 8 rungs, segments are 4.004 s, the buffer is 15 s, and playback is real-time with idling at a full buffer. An audit before this study found three defects:

1. **Round-trip time counted twice.** Puffer's per-chunk throughput, size / (ack - send), already includes the request round trip, and the simulator added one RTT per request on top. *Fix:* the capacity trace uses transfer time = max(ack - send - RTT, 0.5 (ack - send)), and the simulator charges the RTT once. The effect: all baselines gained 0.7 to 1.1 QoE, with no change in their order.
2. **Oracle first decision.** With no measurement yet, the first decision saw the trace's true capacity. *Fix:* the first segment is fetched at the lowest rung, and no policy is consulted.
3. **Near-future RTT.** Policies received the RTT of the second in which the next download starts, which on Puffer traces is measured during that download. *Fix:* policies see the RTT of the last completed download.

**Further protocol fixes:**
- Segment-size information is equalized: every size-aware controller sees the manifest's real sizes of the next segments.
- Trace wraparound and download-cap events are counted.
- A dash.js-style abandonment rule applies identically to all controllers.
- A baseline bug was corrected to match the paper: FESTIVE's efficiency term.

## 4. RC-ABR

**Forecaster.** The forecaster is a two-layer MLP.
- Input: causal features of the measured segment goodputs (log ratios to a median reference level, the level itself, a spread term).
- Output: 15 quantiles of the log mean relative capacity over horizons of 1 to 32 s.
- Training: pinball loss [Koenker and Bassett 1978], on situations from tuned MPC, BOLA, BBA-0, the Fugu approximation and a random policy, run on Puffer TRAIN traces (2022-01-01 to 14), plus one DAgger round [Ross et al. 2011].
- Seeds: five forecasters were trained with different seeds. Each defines one controller ("seed" below).
- Calibration: on whole held-out traces, exceedance matched the nominal levels (0.050 / 0.100 / 0.500 at tau 0.05 / 0.10 / 0.50).

**Planner.** For every rung sequence over a horizon of 5 segments (steps of at most two rungs), the planner rolls out download times on each forecast quantile curve, using real segment sizes and the last RTT. It plays the first rung of the sequence that maximizes expected linear QoE over the quantile scenarios, among sequences that do not stall on the 10%-quantile curve.

**Startup.** Until playback starts, it fetches the lowest rung.

**Settings removed by ablation.** The following were ablated on TRAIN slices and removed, because none moved the weakest claim component by the pre-registered margin:
- online risk control (in the frozen controller the risk level stays at the 10% quantile);
- terminal buffer value;
- stall-onset cost;
- clean-session cap.

The frozen candidate is `pipeline/candidates5/c2r.json`. It holds the settings and the sha256 of each forecaster checkpoint, which every run verifies.

## 5. Evaluation protocol (PREREG5)

**Data.** Stanford Puffer public data. Each window is 240 s; windows are ordered by a hash and split by date:

| split | days | windows | use |
|---|---|---|---|
| train | 2022-01-01 to 14 | 10,000 | every learned component |
| dev-select | 2022-03-01 to 07 | 1,500 | comparator tuning; scoring of the frozen candidate (these windows also selected it in PREREG4) |
| dev-confirm-5 | 2022-04-01 to 07 | 1,500 (1,201 recordings) | one look |
| test-5 (sealed) | 2022-09-01 to 07 | 3,000 (2,242 recordings) | the single sealed run |

The four splits are disjoint by date. The session identifiers of the dev-select, dev-confirm-5 and test-5 windows are pairwise disjoint.

**Comparators.** Three comparators were chosen by a rule fixed in the previous pre-registration (PREREG4, amendment P4-1): the highest-QoE baseline of the primary roster and every baseline within 2% of it on development data.
- **TTP-MPC.** Our approximation of Fugu. Its transmission-time predictor is trained on Puffer TRAIN.
- **MPC.**
- **Pensieve-Puffer.** Pensieve retrained on Puffer TRAIN.

Equal treatment:
- TTP-MPC and MPC were given RC-ABR's startup rule (the lowest rung until playback starts). Pensieve already plays that way.
- With the rule applied, the planning horizons of TTP-MPC and MPC were tuned on dev-select over the pre-registered grid {3, 5, 8}, then frozen (TTP-MPC 5, MPC 3).
- Every size-aware controller sees the same real segment sizes.
- The other baselines of the twelve-baseline roster, BOLA included, were scored on development data only. They are not part of the claim.

**Claim.** The claim was registered before any comparator was tuned. It has to hold for the ML's five-seed per-window mean and for each of the five seeds alone, against every comparator:

| comparator | linear QoE (mu 16, startup priced) | five stall metrics | startup |
|---|---|---|---|
| MPC (+startup rule) | superior | superior | non-inferior |
| Pensieve-Puffer | superior | superior | non-inferior |
| TTP-MPC (+startup rule) | non-inferior, margin 2% of its mean | superior | non-inferior |

- Stall metrics: rebuffer time excluding startup, rebuffer ratio, stall count, longest stall, and stalled-session share.
- Startup margin: max(10% of the comparator's mean, 0.25 s).
- Tests: every test is a one-sided recording-clustered paired bootstrap of the per-window differences [Efron and Tibshirani 1993], with 10,000 resamples and p = (1 + #{bootstrap means <= boundary}) / 10,001.
- alpha is 0.05. The claim is an intersection-union test over 3 comparators x 7 tests x 6 units = 126 tests [Berger 1982], so no multiplicity adjustment is needed.
- A second bootstrap seed must also pass.
- A rule fixed before the training-side sweeps decided which QoE level against TTP-MPC to register. Those sweeps found no setting with QoE superior to TTP-MPC with the startup rule, so the claim registers non-inferiority there.

**Looks.** Each look was logged in a committed ledger with the candidate's and the lock's hashes before it ran. The scoring code is hash-locked. Only the gate script can build the confirmation and test windows, and it refuses to run without an unused logged look. Nothing in the code, candidate, models or comparator settings changed after either look.

## 6. Results

### 6.1 Sealed test (test-5): the registered claim

**The claim holds.** All 126 tests passed (largest p = 2e-4), and the second bootstrap seed also passed. Table 1 gives the per-window means and Table 2 the tests for the five-seed mean. The tests for each seed alone are in `pipeline/p4_runs/p5/test5_c2r/TABLES.md`; all passed.

**Table 1.** Sealed test, per-window means (3,000 windows). Every comparator here uses the same startup rule.

| controller | QoE | rebuffer s | rebuffer ratio | stall count | longest stall s | stalled sessions | startup s | bitrate Mb/s | switches |
|---|---|---|---|---|---|---|---|---|---|
| RC-ABR (5-seed mean) | 13.203 | 0.058 | 0.0003 | 0.033 | 0.050 | 2.5% | 0.327 | 13.82 | 3.08 |
| TTP-MPC (+startup rule) | 13.265 | 0.096 | 0.0005 | 0.078 | 0.080 | 5.2% | 0.327 | 13.98 | 3.60 |
| MPC (+startup rule) | 13.054 | 0.163 | 0.0008 | 0.202 | 0.114 | 9.3% | 0.327 | 13.78 | 4.39 |
| Pensieve-Puffer | 12.939 | 0.311 | 0.0015 | 0.378 | 0.103 | 7.0% | 0.436 | 13.73 | 4.28 |

**Table 2.** Sealed test, five-seed mean. Difference in the good direction (comparator minus ML for stall metrics and startup; ML minus comparator for QoE), with its 95% recording-clustered bootstrap interval. All p <= 1e-4 (the floor).

| comparator | QoE | rebuffer s | rebuffer ratio | stall count | longest stall s | stalled share | startup s |
|---|---|---|---|---|---|---|---|
| TTP-MPC | -0.063 [-0.074, -0.052], NI (bound -0.265) | +0.038 [0.024, 0.053] | +0.0002 [0.0001, 0.0003] | +0.045 [0.033, 0.058] | +0.031 [0.019, 0.044] | +0.027 [0.020, 0.034] | 0.000, NI |
| MPC | +0.149 [0.135, 0.165] | +0.105 [0.083, 0.128] | +0.0005 [0.0004, 0.0006] | +0.169 [0.139, 0.202] | +0.064 [0.049, 0.080] | +0.068 [0.058, 0.079] | 0.000, NI |
| Pensieve-Puffer | +0.264 [0.232, 0.298] | +0.253 [0.184, 0.326] | +0.0012 [0.0009, 0.0016] | +0.345 [0.260, 0.439] | +0.053 [0.032, 0.073] | +0.045 [0.036, 0.055] | +0.109 [0.105, 0.114] |

**Seed stability.** The five seeds are nearly interchangeable on the test:
- QoE ranges from 13.198 to 13.208;
- stalled sessions range from 2.3% to 2.7%;
- rebuffering ranges from 0.055 to 0.062 s.

Each seed alone passes all 21 tests against the three comparators.

**Confirmation days.** The single dev-confirm-5 look (April 2022, 1,500 windows) passed in the same way and with similar effects:
- QoE: -0.063 against TTP-MPC, +0.147 against MPC, +0.337 against Pensieve-Puffer;
- stalled sessions: 3.4% against 6.1%, 12.3% and 9.3%.

### 6.2 Where the QoE differences come from (descriptive)

Linear QoE per window is the mean bitrate, minus 16 x (rebuffer + startup) / 49 segments, minus the switch magnitudes / 49. Table 3 splits the sealed-test QoE difference into these terms exactly (residual 0).

**Table 3.** Decomposition of the QoE difference, RC-ABR (five-seed mean) minus comparator, sealed test.

| comparator | QoE diff | quality (bitrate) | rebuffering | startup | smoothness |
|---|---|---|---|---|---|
| TTP-MPC (+rule) | -0.063 | -0.159 | +0.012 | 0.000 | +0.084 |
| MPC (+rule) | +0.149 | +0.039 | +0.034 | 0.000 | +0.077 |
| Pensieve-Puffer | +0.264 | +0.094 | +0.083 | +0.036 | +0.052 |

**Against the Fugu approximation**, RC-ABR streams 0.16 Mb/s less. It compensates partly with fewer and smaller switches and fewer stalls, but not fully. RC-ABR is the more conservative controller: it buys a 39% rebuffering reduction with about 1.1% of bitrate.

**Against MPC** with equal startup, the lead comes from smoothness and rebuffering, with a small bitrate gain. Startup contributes nothing.

**Against Pensieve-Puffer**, every term favors RC-ABR.

### 6.3 Where RC-ABR does not dominate

- **The Fugu approximation has higher QoE.** Its QoE is 0.063 higher on the test, a small and significant gap (interval -0.074 to -0.052). It is within the registered non-inferiority margin, but it is not zero. We claim fewer stalls at non-inferior QoE against TTP-MPC, not better QoE. Training-side sweeps did not find a setting that reverses this: the stall-safety quantile, the planning horizon, terminal value, stall-onset cost and a retrained forecaster all lie on one quality-versus-stall curve that meets the Fugu approximation's point but does not pass it. A bound check with partial oracle information suggests that strict dominance would need about 10 to 20% of the future-capacity information.
- **BOLA stalls less.** On the development selection windows (descriptive; BOLA is not in the claim and was not run on the test), BOLA at its tuned buffer target compares with RC-ABR as follows:
  - stalled sessions: 2.1% against 4.5%;
  - longest stall: 0.073 against 0.108 s;
  - QoE: 10.76 against 11.53.

  RC-ABR therefore stalls less than every controller at or near its QoE, not less than every controller.

### 6.4 Selection history and the earlier pre-registration

The controller was frozen before PREREG5 (as candidate c2 of PREREG4) and was not changed for it. PREREG4's own sealed test (June 2022) also passed. However, in PREREG4 MPC and the Fugu approximation lacked the startup rule. As a result, RC-ABR's QoE lead there (+0.158 against the Fugu approximation, +0.232 against MPC) was mostly a startup effect: +0.361 and +0.246 of it came from the startup term alone. PREREG5 was registered to remove this confound. With equal startup, the lead against the Fugu approximation becomes the small deficit reported above, while the stall advantage remains.

Earlier exploratory work (pre-registrations 1 to 3 and their development loops) explored many controller variants on development data. Those artifacts are selection-biased and are not evidence for the claim. The confirmatory evidence is the two fresh-day looks of PREREG5 (April and September 2022), each run once.

## 7. Threats to validity

- **Simulation only, one domain.** The results are trace-driven simulation on Puffer fixed-broadband web video, with our simulator's physics (version 4) and abandonment rule. Real players add effects we do not model (TCP dynamics, decoder and rendering behavior).
- **The Fugu baseline is an approximation.** Our TTP-MPC lacks TCP-state inputs, which the simulator cannot provide, and optimizes linear QoE rather than SSIM. The deployed Fugu may anticipate drops better.
- **Small absolute stall levels.** Stalls on the test days are rare. The absolute rebuffering saving against the Fugu approximation is about 0.04 s per 240 s window, even though the relative reductions are large (39 to 81% across comparators).
- **Linear QoE weights.** The QoE claims depend on the linear QoE with mu = 16. The stall claims do not.
- **Not a guarantee.** The chance constraint uses a calibrated forecast quantile. It does not certify a stall rate.
- **Comparator tuning.** Only the planning horizon of TTP-MPC and MPC was tuned (grid {3, 5, 8}), on the same dev-select windows that selected RC-ABR. Pensieve-Puffer was not retrained for PREREG5.
- **Selection.** The candidate and the comparators' settings were chosen on dev-select windows, so dev-select results are optimistic. The confirmation and test days were each read once.
- **Execution.** The sealed test was started once in an earlier container that was reclaimed before writing a result. It was then run once to completion with the same logged look, candidate and code. One attempt in the new container stopped at import because a dependency was missing, before any window was built.
- **Software.** The two fresh-day looks ran on PyTorch 2.14.1; the repository's dependency file pins 2.2.2. The committed development rows are reproduced exactly under 2.14.1 (`pipeline/test_rcabr5_model.py`).

## 8. Conclusion

Five independently trained forecasters, each inside the same chance-constrained planner, give a learned ABR controller with three properties under a pre-registered single sealed test on fresh Puffer days, against comparators given equal information and equal startup rules:
- it stalls significantly less than a Fugu-style learned MPC, MPC and a retrained Pensieve, on all five stall metrics;
- it has higher QoE than MPC and Pensieve;
- its QoE is non-inferior to, and slightly below, the Fugu approximation.

The evaluation also shows how easily a QoE "win" can come from an unequal rule, here the startup rule, rather than from better decisions. It also shows that common simulator defects can silently bias trace-driven ABR comparisons; both should be checked in any such study.

## Reproducibility

The code, the frozen candidate, the model checkpoints, the per-window results of every look and the look ledger are in the project repository.
- `pipeline/REPRODUCE_PREREG5.md`: environment, hashes and commands.
- `pipeline/rcabr5_model.py`: loads the frozen controller and plays a trace.

## References

*(All entries flagged "to verify": check every bibliographic detail and add DOIs before submission. No DOI is given where it was not checked.)*

1. Akhtar, Z., et al. Oboe: Auto-tuning Video ABR Algorithms to Network Conditions. ACM SIGCOMM 2018. (to verify)
2. Berger, R. L. Multiparameter Hypothesis Testing and Acceptance Sampling. Technometrics 24(4), 1982. (to verify)
3. Charnes, A., Cooper, W. W. Chance-Constrained Programming. Management Science 6(1), 1959. (to verify)
4. Dobrian, F., et al. Understanding the Impact of Video Quality on User Engagement. ACM SIGCOMM 2011. (to verify)
5. Efron, B., Tibshirani, R. J. An Introduction to the Bootstrap. Chapman and Hall, 1993. (to verify)
6. Huang, T.-Y., Johari, R., McKeown, N., Trunnell, M., Watson, M. A Buffer-Based Approach to Rate Adaptation: Evidence from a Large Video Streaming Service. ACM SIGCOMM 2014. (to verify)
7. Huang, T., et al. Comyco: Quality-Aware Adaptive Video Streaming via Imitation Learning. ACM Multimedia 2019. (to verify)
8. Jiang, J., Sekar, V., Zhang, H. Improving Fairness, Efficiency, and Stability in HTTP-Based Adaptive Video Streaming with FESTIVE. ACM CoNEXT 2012. (to verify)
9. Koenker, R., Bassett, G. Regression Quantiles. Econometrica 46(1), 1978. (to verify)
10. Mao, H., Netravali, R., Alizadeh, M. Neural Adaptive Video Streaming with Pensieve. ACM SIGCOMM 2017. (to verify)
11. Mnih, V., et al. Asynchronous Methods for Deep Reinforcement Learning. ICML 2016. (to verify)
12. Nosek, B. A., Ebersole, C. R., DeHaven, A. C., Mellor, D. T. The Preregistration Revolution. PNAS 115(11), 2018. (to verify)
13. Ross, S., Gordon, G., Bagnell, J. A. A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning. AISTATS 2011. (to verify)
14. Spiteri, K., Urgaonkar, R., Sitaraman, R. K. BOLA: Near-Optimal Bitrate Adaptation for Online Videos. IEEE INFOCOM 2016. (to verify)
15. Yan, F. Y., Ayers, H., Zhu, C., Fouladi, S., Hong, J., Zhang, K., Levis, P., Winstein, K. Learning in situ: a Randomized Experiment in Video Streaming. USENIX NSDI 2020. (to verify)
16. Yin, X., Jindal, A., Sekar, V., Sinopoli, B. A Control-Theoretic Approach for Dynamic Adaptive Video Streaming over HTTP. ACM SIGCOMM 2015. (to verify)
