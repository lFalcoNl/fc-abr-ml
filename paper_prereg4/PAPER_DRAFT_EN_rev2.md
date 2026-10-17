# A Chance-Constrained Learned ABR Controller That Stalls Less Than Fugu-Style, Pensieve and MPC Baselines at Non-Inferior QoE: A Pre-Registered Sealed-Test Evaluation

*Draft for an English-language Scopus venue. Author: P. Makohon. Status: revision 2 of the first full draft, 2026-10-17: the claim is restated as registered (non-inferior QoE, superior stalls) after an independent audit (`pipeline/SEALED_AUDIT_c2.md`, `pipeline/REVIEW_PREREG4.md`). Every number comes from the committed evidence chain (`pipeline/PREREG4_MANIFEST.json`) and `pipeline/audit_prereg4.py`.*

## Abstract

Adaptive bitrate (ABR) controllers trade video quality against playback stalls, and learned controllers are often reported to win on aggregate quality-of-experience (QoE) scores that hide this trade-off.

We present RC-ABR, a learned controller with two parts:
- a quantile forecaster of future link capacity, trained on Puffer traces;
- a chance-constrained model-predictive planner that maximizes expected QoE while avoiding stalls on a low forecast quantile.

We evaluate it under a pre-registered protocol, with a single sealed test on 3,000 held-out Puffer sessions. The protocol includes:
- a corrected trace-driven simulator (we document three simulator defects that bias ABR comparisons);
- fair baselines with equal segment-size information and in-domain training;
- a comparator chosen by rule.

Against a comparator set fixed by rule before any look (a simulator-faithful approximation of Puffer's Fugu, Pensieve retrained on Puffer, and MPC), RC-ABR was non-inferior on QoE and significantly better on all five stall metrics:
- rebuffering 26% lower than the Fugu approximation;
- longest stall 37% shorter;
- stalled sessions 3.3% vs 6.3%.

Every component passed at alpha 0.05 under an intersection-union test, for the five-seed mean and for each of the five training seeds on its own, on a confirmation set and on the single sealed test. Two limits are part of the result. A buffer-based controller (BOLA) stalls less, at substantially lower QoE. And RC-ABR's higher mean QoE is not evidence of better decisions: it comes from a startup rule (the lowest rung until playback starts) that MPC and the Fugu approximation do not use; given the same rule on development windows, the Fugu approximation's QoE is 0.05 higher, within the pre-registered margin, while RC-ABR stalls significantly less.

## 1. Introduction

**The problem.** HTTP adaptive streaming players choose a bitrate for every segment. Choosing high improves picture quality but risks emptying the buffer, and a stall is the single most damaging event for viewer engagement [Dobrian et al. 2011]. Controllers differ in how they form this trade-off:
- rate-based controllers follow a throughput estimate;
- buffer-based controllers map buffer level to bitrate [Huang et al. 2014; Spiteri et al. 2016];
- control-theoretic controllers plan over a horizon [Yin et al. 2015];
- learned controllers are trained by reinforcement learning [Mao et al. 2017] or in situ on real traffic [Yan et al. 2020].

**Why many reported wins are fragile.** They are measured as a single scalar QoE score. They are evaluated on the same traces used for development. They compare against baselines that are weakened, mis-tuned, or given less information than the proposed method.

**Contributions:**
1. **A compact learned controller (RC-ABR).** It combines a quantile capacity forecaster with chance-constrained MPC. Its design was reduced by a training-side ablation, from a 65-setting heuristic stack to one structural rule.
2. **Three simulator defects that bias trace-driven ABR evaluation, and their fixes.** Each is pinned by a regression test:
   - double-counted round-trip time;
   - an oracle first decision;
   - a near-future RTT observation.
3. **A pre-registered evaluation** with:
   - fair baselines, including a Fugu approximation and an in-domain Pensieve;
   - a rule-based comparator with an anti-softening safeguard;
   - an intersection-union claim over QoE and five stall metrics;
   - a dev-confirm gate before a single sealed test.
4. **A sealed-test result** in which RC-ABR has non-inferior QoE and significantly fewer stalls of every kind than every baseline at or near the top of the QoE range, together with an explicit statement of where it does not dominate, and an equal-startup control showing which part of its QoE lead is a startup effect.

## 2. Related work

- **Throughput-, buffer- and control-based ABR.** FESTIVE [Jiang et al. 2012] combines a harmonic-mean throughput estimate with gradual switching for fairness and stability. BBA [Huang et al. 2014] and BOLA [Spiteri et al. 2016] use the buffer as the primary signal; BOLA is the default buffer rule of the dash.js reference player. MPC and RobustMPC [Yin et al. 2015] optimize a linear QoE over a horizon on a throughput forecast. Oboe [Akhtar et al. 2018] tunes such controllers to network conditions.
- **Learned ABR.** Pensieve [Mao et al. 2017] trains an actor-critic policy [Mnih et al. 2016] in simulation. Comyco [Huang et al. 2019] uses imitation learning. Fugu [Yan et al. 2020] learns a transmission-time predictor in situ on the Puffer platform and plans with stochastic MPC; it was deployed on Puffer and evaluated in a randomized trial.
- **Where RC-ABR sits.** It is closest to Fugu: a learned predictor inside a planner. It differs in three ways:
  - it predicts quantiles of future capacity rather than per-chunk transmission-time distributions;
  - it plans under a chance constraint [Charnes and Cooper 1959] rather than over the expected objective alone;
  - it is evaluated under pre-registration [Nosek et al. 2018].

## 3. Simulator audit: three defects that bias ABR comparisons

We use a chunk-level, tick-accurate trace-driven simulator. The ladder is 0.2 to 16 Mb/s in 8 rungs, segments are 4.004 s, the buffer is 15 s, and playback is real-time with idling at a full buffer. An audit before this study found three defects:

1. **Round-trip time counted twice.** Puffer's per-chunk throughput, size / (ack − send), already includes the request round trip, and the simulator added one RTT per request on top. *Fix:* the capacity trace uses transfer time = max(ack − send − RTT, 0.5 (ack − send)), and the simulator charges the RTT once. The effect: all baselines gained 0.7 to 1.1 QoE, with no change in their order.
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
- Output: the 15 quantiles TAUS of the log mean relative capacity over horizons of 1 to 32 s.
- Training: pinball loss [Koenker and Bassett 1978], on situations from tuned MPC, BOLA, BBA-0, the Fugu approximation and a random policy, run on Puffer TRAIN traces, plus one DAgger round [Ross et al. 2011].
- Validation: whole held-out traces. Held-out exceedance matched the nominal levels (0.050 / 0.100 / 0.500 at tau 0.05 / 0.10 / 0.50).

**Planner.** For every rung sequence over a horizon of 5 segments (steps of at most two rungs), the planner rolls out download times on each forecast quantile curve, using real segment sizes and the last RTT. It then chooses the first rung of the sequence that maximizes expected linear QoE over the quantile scenarios, among sequences that do not stall on the 10%-quantile curve.

**Startup.** During the startup fill it fetches the lowest rung.

**Settings.** Candidate settings were optimized on one TRAIN slice and ablated on another:
- online risk control;
- terminal buffer value;
- stall-onset cost;
- clean-session cap.

None changed the weakest claim component by the pre-registered margin, so all were removed. The startup rule was added after the first candidate failed only on startup non-inferiority. It was adopted on TRAIN data under a rule committed before its result.

## 5. Evaluation protocol

**Data.** Stanford Puffer public data, 240 s windows ordered by hash, split by date:
- train: 2022-01-01 to 14;
- dev: 2022-03-01 to 07, split into a selection set and a confirmation set;
- sealed test: 2022-06-01 to 07, 3,000 windows from 2,109 sessions.

**Baselines.** Twelve were tuned on the selection set over pre-registered grids:
- TTP-MPC (Fugu approximation; its predictor is trained on Puffer TRAIN);
- Pensieve retrained on Puffer TRAIN;
- two older Pensieve checkpoints;
- MPC and RobustMPC;
- BOLA, BBA-0, FESTIVE;
- dash.js throughput and Dynamic, hls.js.

The primary roster of the confirmatory looks is the strongest three: TTP-MPC, Pensieve-Puffer, BOLA. A safeguard returns any other baseline within 2% of the best QoE; this added MPC.

**Comparator and claim.**
- The comparator set is the highest-QoE primary baseline and every baseline within 2% of it: TTP-MPC, Pensieve-Puffer and MPC.
- Against each, the claim requires all of the following:
  - QoE non-inferiority (margin 2%);
  - superiority on rebuffer time, rebuffer ratio, stall count, longest stall and stalled-session share;
  - startup non-inferiority (margin max(10%, 0.25 s)).
- Every test is one-sided, using a session-clustered paired bootstrap with 10,000 resamples [Efron and Tibshirani 1993].
- The claim is an intersection-union test [Berger 1982], so no multiplicity adjustment is needed.

**Looks.** One dev-confirm look and one sealed test were each logged in a committed ledger before running, with the candidate's hash and the lock's hash. The code is hash-locked, and nothing in the code, candidate, models or lock changed after the looks. Session identifiers are disjoint across train, dev and test (21,449, 2,040 and 2,109 sessions). The tests were recomputed independently from the committed per-window rows (`audit_prereg4.py`).

## 6. Results

Table 1 gives the sealed-test means and Table 2 the claim tests (`FINAL_RESULT.md`).

**Against the Fugu approximation:**
- QoE: 12.956 vs 12.798, +0.158 [0.133, 0.183].
- Rebuffer time: 0.143 vs 0.194 s, −0.051 [0.027, 0.077].
- Longest stall: 0.074 vs 0.117 s, −0.043 [0.023, 0.064].
- Stalled sessions: 3.3% vs 6.3%.
- Startup: 0.38 vs 1.48 s.

**Against Pensieve-Puffer and MPC:** the margins are larger. For example, rebuffering is −0.323 s and −0.142 s respectively.

All 21 components passed with p at the bootstrap floor, under both bootstrap seeds. The claim also passes for each of the five training seeds on its own, on the confirmation set and on the sealed test (sealed-test QoE 12.948 to 12.962 across seeds, stalled sessions 3.2% to 3.4%). The QoE difference to TTP-MPC is +0.230 / +0.243 / +0.158 on the selection set, the confirmation set and the sealed test; it is a non-inferiority result (margin 0.256 on the test), not a registered superiority claim.

**Where RC-ABR does not dominate.** BOLA stalls less on every stall metric:
- rebuffering 0.119 s;
- 2.0% stalled sessions.

Its QoE is 0.69 lower. RC-ABR therefore stalls less than every method at or near its QoE, and does not have the lowest stalls overall.

**Where the QoE lead comes from.** Linear QoE is mean quality, minus 16 (rebuffering + startup) / 49 segments, minus smoothness. Decomposing the sealed-test difference to TTP-MPC (+0.158): quality -0.372, rebuffering +0.017, smoothness +0.152, startup +0.361. The lead is the startup term: RC-ABR fetches the lowest rung until playback starts (as BOLA and Pensieve do) and starts in 0.38 s; MPC and the Fugu approximation plan during the fill and start in 1.1 to 1.5 s. Against MPC the same decomposition gives +0.232 = startup +0.246 - 0.014 from the rest; against Pensieve-Puffer the lead is genuine (+0.319 without startup). **Equal-startup control** (development selection set, 1,500 windows, confirmatory physics; the sealed test was not read again): MPC and TTP-MPC given the same rule start in the same 0.47 s. RC-ABR's QoE is then +0.177 above MPC and 0.053 below TTP-MPC (90% interval -0.069 to -0.035; the non-inferiority margin is 0.23), and RC-ABR remains significantly better on all five stall metrics against both (rebuffering -0.09 s and stalled sessions -3.8 points against TTP-MPC). We therefore claim fewer stalls at non-inferior QoE, not higher QoE.

## 7. Threats to validity

- **The Fugu baseline is an approximation.** Our TTP-MPC lacks TCP-state inputs, which the simulator cannot provide, and optimizes linear QoE rather than SSIM. Deployed Fugu may anticipate drops better.
- **Simulation only.** Results are trace-driven simulation in one domain: fixed broadband.
- **Small absolute stall levels.** Stalls on the test set are rare, so the absolute rebuffering saving is about 0.05 s per 200 s session, even though the relative reductions are large.
- **Not a guarantee.** The chance constraint uses a calibrated forecast quantile. It is not a certificate of a stall rate.
- **Selection bias.** Two candidates were scored on the selection set, and the confirmation and test sets were each looked at once. The equal-startup control is on the selection set, where the candidate and the baselines' settings were chosen; the comparators' settings were not re-tuned with the startup rule.
- **Unequal startup handling.** The registered roster did not give MPC and TTP-MPC a startup rule; the registered claim is unaffected (QoE is tested for non-inferiority), but the reported QoE and startup differences to those two are partly a consequence of it.
- **Test days reused.** The test days were also the test days of an earlier, closed pre-registration (PREREG3) that took no test look; PREREG4's single sealed run is the only evaluation made on them.

## 8. Conclusion

A compact learned controller can stall significantly less than strong, fairly trained and fairly informed baselines, including a Fugu-style learned MPC, on all five stall metrics at once, while keeping QoE non-inferior. We show this in a pre-registered single sealed test, and for each of five training seeds. Its higher mean QoE is mostly a startup-rule effect and should not be read as better quality decisions. Three common simulator defects can silently bias such comparisons, and should be checked in any trace-driven ABR study.

## References

*(Verify every bibliographic detail before submission. No DOI is given where it was not checked.)*

1. Akhtar, Z., et al. Oboe: Auto-tuning Video ABR Algorithms to Network Conditions. ACM SIGCOMM 2018.
2. Berger, R. L. Multiparameter Hypothesis Testing and Acceptance Sampling. Technometrics 24(4), 1982.
3. Charnes, A., Cooper, W. W. Chance-Constrained Programming. Management Science 6(1), 1959.
4. Dobrian, F., et al. Understanding the Impact of Video Quality on User Engagement. ACM SIGCOMM 2011.
5. Efron, B., Tibshirani, R. J. An Introduction to the Bootstrap. Chapman and Hall, 1993.
6. Huang, T.-Y., Johari, R., McKeown, N., Trunnell, M., Watson, M. A Buffer-Based Approach to Rate Adaptation: Evidence from a Large Video Streaming Service. ACM SIGCOMM 2014.
7. Huang, T., et al. Comyco: Quality-Aware Adaptive Video Streaming via Imitation Learning. ACM Multimedia 2019.
8. Jiang, J., Sekar, V., Zhang, H. Improving Fairness, Efficiency, and Stability in HTTP-Based Adaptive Video Streaming with FESTIVE. ACM CoNEXT 2012.
9. Koenker, R., Bassett, G. Regression Quantiles. Econometrica 46(1), 1978.
10. Mao, H., Netravali, R., Alizadeh, M. Neural Adaptive Video Streaming with Pensieve. ACM SIGCOMM 2017.
11. Mnih, V., et al. Asynchronous Methods for Deep Reinforcement Learning. ICML 2016.
12. Nosek, B. A., Ebersole, C. R., DeHaven, A. C., Mellor, D. T. The Preregistration Revolution. PNAS 115(11), 2018.
13. Ross, S., Gordon, G., Bagnell, J. A. A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning. AISTATS 2011.
14. Spiteri, K., Urgaonkar, R., Sitaraman, R. K. BOLA: Near-Optimal Bitrate Adaptation for Online Videos. IEEE INFOCOM 2016.
15. Yan, F. Y., Ayers, H., Zhu, C., Fouladi, S., Hong, J., Zhang, K., Levis, P., Winstein, K. Learning in situ: a Randomized Experiment in Video Streaming. USENIX NSDI 2020.
16. Yin, X., Jindal, A., Sekar, V., Sinopoli, B. A Control-Theoretic Approach for Dynamic Adaptive Video Streaming over HTTP. ACM SIGCOMM 2015.
