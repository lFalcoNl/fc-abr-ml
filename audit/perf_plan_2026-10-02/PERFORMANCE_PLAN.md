# What can legitimately make this controller win

Engineering and ML audit of `abr_v2/`, grounded in the code and the frozen
evidence. No run longer than a re-scoring was performed. Nothing was modified.

## The decomposition that should drive every decision

Aggregate oracle regret is 0.453. Per scenario, remaining headroom
(oracle minus ours) and our mean stall seconds per session:

| scenario | ours | oracle | headroom | our stalls |
|---|---:|---:|---:|---:|
| starlink | 1.27 | 2.25 | **0.98** | 2.90 s |
| lte_good | 5.23 | 6.09 | **0.86** | 2.72 s |
| fourg_commute | 1.70 | 2.44 | **0.74** | 3.77 s |
| wifi_home | 3.98 | 4.50 | 0.52 | 0.71 s |
| cellular_tunnel | 0.41 | 0.85 | 0.44 | 0.98 s |
| lte_congested | 1.45 | 1.88 | 0.43 | 1.81 s |
| wifi_roaming | 1.76 | 1.99 | 0.23 | 0.75 s |
| throttled | 1.23 | 1.43 | 0.20 | 0.76 s |
| cable | 14.24 | 14.37 | 0.13 | 0.23 s |
| fiber | 16.00 | 16.00 | **0.00** | 0.00 s |

Three scenarios hold **57 % of all remaining headroom**, and they are the three
with the highest stall time. At mu = 16 over ~30 segments, lte_good's 2.72 s of
rebuffering costs 1.45 QoE against a headroom of 0.86: **the remaining gap is
stall-driven, not bitrate-driven.** Anything that genuinely reduces stalls on
volatile links converts almost one-for-one into the headline metric.

**Caveat on the ceiling itself.** The oracle is a receding-horizon planner, not
a supremum, and it is beaten by causal policies: on `cable`, comyco scores
15.28 and the certificate-only ablation 14.41 against an oracle of 14.37. So
0.453 **understates** the true headroom, and the "60 to 98 % of the winnable
gap" reading is measured against a soft ceiling.

## 1. Model architecture

Current (`model/network.py`, `config.ModelConfig`): 2-layer LSTM, hidden 256,
additive attention pool over a 10-step window, trunk 384, three heads (actor,
per-rung stall risk, 9-dim predictor).

**The architecture is not the bottleneck. Its wiring is.** The LCB that sets
the controller's legal ceiling is produced by dims 4-6 of the *predictor* head,
which the module docstring itself calls "a training auxiliary, **not a runtime
decision input**". It is a runtime decision input: it is the certificate's
bound. That head shares a trunk with the actor and carries loss coefficient
**0.26** against the actor's 1.0 and the stall head's 0.9. The single quantity
that decides how high the controller may legally ride gets the least gradient
and no dedicated capacity.

- **Worth doing:** split the quantile predictor into its own branch off the
  pooled representation and raise its coefficient. Cheap, low risk.
- **Not worth doing:** a transformer encoder. The sequence is 10 tokens; LSTM
  plus attention pooling is adequate at that length and the parameter budget is
  better spent on the bound.
- **Already tried and rejected, do not repeat:** the critic and action-value
  heads were dropped because "the action-value head was trained at a large
  coefficient yet distrusted to a 0.20 blend weight at runtime"
  (`network.py` docstring).
- **Ensembling:** `model/ensemble.py` exists and `deployment_decision.json`
  records that a single seed-123 model was selected over the ensemble. Honest
  ensembling of the *bound* (not the actor) is a different question and is
  defensible, but it multiplies inference cost in a browser where inference
  latency is already a measured feature.

## 2. Features

32 features (`features/schema.py`) with slope, delta and coefficient-of-
variation derivatives of every cross-layer channel, including
`queue_delay_slope_ms`, which is the precursor signal. This schema is good.

**Available and unused: the next segment's size at each rung.** Pensieve's
canonical input includes it; this model has no size feature at all. The real
VBR sizes exist in the repository (`_work/scopus/pensieve/video_sizes.json`,
and the first-generation browser used them, documenting that "rung 7 varies
7.82-8.66 MB, so real sizes matter, nominal CBR would mis-certify"). Download
time is size over throughput; the model currently sees the throughput half and
infers the other half from a constant.

**Also unused:** remaining session length, which governs endgame behaviour.

**Not available, do not plan for it:** TCP retransmit counts and radio RSRP.
Browser JavaScript cannot read either, and the simulator does not model them.
Any paper claim resting on them would be unimplementable in this stack.

**The real leakage risk is not in the code.** `RawTick` is causal and the
dataset builder uses only past ticks. The exposure is in the generator: in
`data/traces.py` a queue-delay ramp occurs if and only if a fade follows, with
no false positives, so the model can learn an oracle that will not exist on a
real network. That is a training-data problem, not a feature problem.

## 3. Training

`config.TrainConfig` is sane: 100 epochs, batch 512, lr 5e-4 with warmup and
cosine decay, weight decay 1e-4, grad clip 0.8, label smoothing 0.04.
Checkpoint selection is on **validation QoE**, gated by a rank-accuracy
threshold of 0.85, which is the right objective. Three weaknesses:

1. **The imitation target is a heuristic, not the optimum.** `training/teacher.py`
   labels with a 5-segment lookahead plus a myopic tail. `eval/oracle.py`
   already computes an exact dynamic program. The actor's ceiling is its
   teacher's quality; imitating the DP raises that ceiling directly.
2. **QoE selection runs only every `sim_every` epochs**, so the best-QoE
   checkpoint is searched on a subsample.
3. **Training data is one generator.** All ten scenarios are
   `(mean_kbps, volatility, fade_prob)` triples of the same AR(1)-plus-fade
   process (`data/scenarios.py:30-47`).

**On real public traces.** `datasets/real_traces/` already contains
`mobile_3g_fade` and `mobile_4g_lte` (16 files, Norway HSDPA-style naming), and
`data/traces.py:load_trace` already parses per-second trace JSON. The loader
and the data are present; nothing in the evaluation path calls them. Training
and evaluating on them would almost certainly **lower** the measured QoE,
because the precursor crutch disappears, and would raise external validity by
far more than it costs. It is the single change that most improves how a
reviewer reads the result, and it is cheap because the plumbing exists.

## 4. Policy and safety layer

This is where measurable performance is being given away.

**4.1 The bound is trained on the wrong quantity.** `training/dataset.py:86`
sets all three quantile targets to `label.next_tp_kbps`, the next segment's
throughput. The certificate holds a rung for H = 5 segments and needs the
minimum over that horizon. A one-step lower quantile is simultaneously too
loose for the horizon (so stalls survive on volatile links, which is the 57 %)
and, on stable links, pointlessly tight relative to what the link sustains.

**4.2 The conformal correction activates too early and with a slightly
anti-conservative index.** `policy/neural.py:109-113` and `policy/lcb.py:64-68`
use `_MIN_CALIB = 3` and `k = ceil((1 - delta) * n) - 1`. The split-conformal
index is `ceil((n + 1)(1 - delta))`; using `n` makes the margin too small. At
delta = 0.2 the quantile is not representable below n = 4 at all, so the first
three decisions of every session run on a bound with no finite-sample meaning,
and before that on a flat `point * (1 - delta)` discount. With ~30 decisions
per session that is roughly the first 10 % of every session.

**4.3 Over-conservatism on abundant links is measurable.** On `cable` we score
14.24 with 0.23 s of stalls while comyco scores 15.28 with 1.19 s. Converting
0.96 s of extra stall costs 0.51 QoE at mu = 16, yet comyco is 1.04 ahead: we
are surrendering roughly 1.55 of bitrate and smoothness to buy 0.51 of stall
safety. On a link whose mean is 18 Mb/s that is a bad trade, and it is the
largest single-scenario deficit in the roster.

**4.4 The `max_up` cap.** 3 in the frozen evidence contract, 4 in the deployed
artifact. A hard cap on rungs climbed per decision is exactly what prevents
recovering quality quickly on a stable link after a transient.

**4.5 Two structural holes, already documented in the review audit.** Rung 0 is
admitted unconditionally and is outside the lemma; the certificate is inactive
during the startup fill. Neither costs QoE directly, but both mean the stall
figures are not attributable to the certificate in the way the paper claims.

## 5. The honest ceiling

**Genuinely closable:**

- **starlink, lte_good, fourg_commute (0.98 + 0.86 + 0.74 = 2.58 of 4.53).**
  All three are stall-dominated and all three are exactly where a horizon-
  correct bound should help. This is the real prize.
- **cable (deficit 1.04 against the best baseline).** Pure over-conservatism on
  an abundant link; the ceiling here is soft, since a causal policy already
  exceeded the oracle.
- **lte_good, wifi_home, throttled (we trail RobustMPC by 0.09, 0.29, 0.10).**
  Small, and the oracle headroom over RobustMPC on throttled is only 0.10, so
  two of these three are nearly saturated.

**Not closable, do not spend effort:**

- **fiber: headroom exactly 0.00.** FC-ABR, RobustMPC and the oracle all score
  the 16.000 ceiling. Nothing to win, by construction of the metric.
- **throttled: oracle headroom over RobustMPC is 0.10.** Genuinely oracle-thin.
- **cellular_tunnel and wifi_roaming** are already at +2.66 and +2.47 over
  RobustMPC against oracle margins of 3.10 and 2.69: 86 % and 92 % captured.
  What remains is physics.

**And one claim that must be retired regardless of any of this:** beating
RobustMPC currently means beating `policy/classics.py:98-110`, which computes a
harmonic mean, multiplies by 0.9 and picks the highest rung under it. It never
reads the buffer and never plans. Until it is a real MPC, the +0.908 margin is
not a result about model-predictive control, and no amount of model improvement
makes that comparison meaningful.

## Prioritized: top five, by expected gain per unit effort

| # | Change | Files | Expected effect | Effort | Risk |
|---|---|---|---|---|---|
| 1 | **Train the quantile head on the realised horizon minimum** instead of next-segment throughput | `training/teacher.py` (add the label), `training/dataset.py:86` | Attacks the 57 % of headroom that is stall-driven on the three volatile scenarios. Also converts Theorem 1 from unsupported to supported, so it is a correctness fix that pays performance. Plausible +0.2 to +0.35 aggregate; unverified until run. | Label change is small; requires a full retrain and roster re-run | Medium. The bound becomes more conservative on volatile links, which may cost bitrate on calm ones. Mitigate by sweeping delta on validation afterwards. |
| 2 | **Fix the conformal activation and index** | `policy/neural.py:109-113`, `policy/lcb.py:64-68` | Removes a meaningless bound over the first ~10 % of every session and a systematic under-margin thereafter. Small but uniform, and it makes the coverage number honest. | Hours, no retrain | Low. Changes early-session behaviour only; validate on the validation seeds. |
| 3 | **Give the model the next segment's size per rung** | `features/schema.py`, `features/pipeline.py`, `features/codegen_js.py`, browser contract | Download time is size over throughput and the model currently sees one factor. Standard in Pensieve, defensible, and the real VBR sizes are already in the repository. Should help most where sizes vary and buffers are tight. | Moderate: schema change touches the ONNX contract, the JS codegen and the parity gate | Medium. Feature-contract change invalidates the frozen checkpoint, so it rides with change 1's retrain. |
| 4 | **Promote the quantile head out of the auxiliary and raise its coefficient** | `model/network.py`, `config.TrainConfig.predictor_coef` | The bound sets the legal ceiling yet gets coefficient 0.26 and no dedicated capacity. Cheapest way to make changes 1 and 3 actually land. | Hours of code, rides with the same retrain | Low. Worst case the actor loses a little shared capacity; measurable on validation. |
| 5 | **Evaluate, and ideally train, on the real traces already in `datasets/real_traces/`** | `data/traces.py` (loader exists), `data/scenarios.py`, eval harness | Does not raise the number; raises its meaning. Removes the deterministic-precursor crutch that currently flatters the mechanism claim, and is the one change that converts "wins in our generator" into "wins on recorded networks". | Moderate: unzip, normalise to the per-second schema, add a suite | Low technically, **high to the narrative**: measured QoE will probably fall. That is the point. |

**Deliberately not in the top five:** transformer encoder (sequence too short),
actor ensembling (already selected against, and inference latency is a measured
browser cost), reward shaping on the actor (it is imitation, not RL; fix the
teacher instead), and anything tuned per scenario (indefensible).

**One prerequisite that is not a performance change but gates the claim:**
implement RobustMPC properly, or rename it. Improving the model while the
headline comparator is a mislabelled rate heuristic does not produce a win a
reviewer will accept.
