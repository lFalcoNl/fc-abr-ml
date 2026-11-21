# Research Novelty and Publication Positioning

This document defines the intended scientific contribution of
AdaptiveMLStreaming and separates implemented research claims from claims that
still require measured evidence. It is written to support a future
Scopus-style paper, not to inflate results before experiments prove them.

## 1. Proposed Scientific Contribution

The proposed contribution is:

**Telemetry-Rich QoE-Aware Risk-Predictive ABR for Browser-Based HLS
Streaming**

The system studies adaptive bitrate selection as a candidate-action scoring
problem. At each decision step, the advanced policy should estimate the
expected QoE and risk of each available bitrate level, then select the action
with the best quality, stability, and rebuffer tradeoff.

The project combines:

- deterministic HLS trace replay in a real browser runtime
- ONNX Runtime Web inference inside the HLS.js player loop
- telemetry-rich runtime state modeling across network, buffer, HLS warning,
  QoE, and resource-pressure signals
- one shared QoE objective across runtime, dataset construction, training, and
  evaluation
- teacher-guided action-value learning from training-only expert/oracle
  trajectories
- Docker-based reproducibility for trace generation, experiment execution,
  dataset generation, training, deployment, and result comparison

The intended paper contribution is not simply "ML beats throughput and buffer
ABR." The stronger contribution is a reproducible framework and method for
learning QoE-aware bitrate action values under browser-realistic HLS playback.

The current schema is documented in:

```text
docs/feature_schema.md
```

It separates causal runtime ML features from training-only labels and
debug/reporting telemetry. This separation is part of the scientific design:
the model can learn from future outcomes offline, but browser inference can only
use information measurable before the bitrate decision.

## 1.1 Ablation Evidence Plan

The publication claim should be supported by an explicit ablation study, not
only by a single "advanced beats baseline" table. The ablation protocol is
defined in:

```text
docs/ablation_study.md
ml/shared/ablation_variants.json
```

The planned variants are:

- `advanced_basic`: throughput/buffer-oriented features only
- `advanced_telemetry`: full telemetry features without teacher trajectories
- `advanced_teacher`: telemetry plus training-only teacher trajectories
- `advanced_action_value`: basic features plus candidate action-value scoring
- `advanced_full`: telemetry plus teacher trajectories, action-value learning,
  and runtime QoE/risk safety scoring

This ablation is important for Scopus-level positioning because it tests
whether each proposed contribution adds measurable value. A valid claim should
show that the full method improves because of telemetry-rich state modeling,
teacher-guided trajectory learning, and action-value/risk scoring, not because
of random variation or a favorable trace subset.

## 2. Difference from Standard Throughput-Based ABR

Throughput-based ABR usually maps recent measured throughput to the highest
apparently supportable bitrate. That makes it vulnerable to:

- temporary bandwidth spikes
- false recovery after a collapse
- high RTT or queue delay when downlink bandwidth still appears adequate
- excessive switching under jitter
- stalls after sudden fades

This project's advanced policy is designed to use more than raw throughput:

- buffer level and buffer trend
- RTT/latency and latency trend
- queue pressure indicators
- recent stall context
- recent switch context
- candidate download risk
- expected future QoE per bitrate action

The research question is whether these additional causal runtime signals allow
better bitrate decisions than recent-throughput heuristics under unstable
network conditions.

For publication figures, the hard traces must also expose positive decision
opportunities, not only collapses. The current trace generator includes
recovery/coexistence windows after risk events so that a successful policy can
show visible bitrate discovery: preserving buffer during queue or jitter risk,
then spending buffer on 1390/3937 kbps when RTT, queue delay, jitter, loss, and
throughput become jointly safe. This is essential because a policy that wins
only by remaining at 707 kbps is not a convincing scientific contribution.

## 3. Difference from Buffer-Based ABR

Buffer-based ABR usually reacts to current buffer occupancy and chooses bitrate
based on fixed buffer thresholds. It can be robust, but may:

- react late to network degradation
- miss early queue/latency warning signs
- remain too conservative after recovery
- underuse stable high-capacity periods
- fail to distinguish true recovery from transient recovery

The advanced policy is designed to keep buffer protection while adding
prediction and action scoring. It should not remain permanently conservative
when throughput, RTT, queue pressure, and buffer trend indicate safe capacity.

## 4. Difference from Simple Imitation-Learning ABR

A simple imitation-learning ABR model would learn:

```text
state -> bitrate selected by previous algorithm
```

That is scientifically weak because the model can memorize baseline mistakes.
It may copy throughput overreaction, buffer conservatism, or old advanced-policy
errors.

This project instead supports decision-quality learning:

```text
state + candidate bitrate -> expected future QoE / action value / risk
```

The dataset builder already stores counterfactual `action_scores` for the
bitrate ladder. These labels are intended to represent action quality, not just
the historical bitrate that happened to be selected.

Training-only teacher trajectories further enrich the dataset with examples of
better decisions under specific causal patterns:

- safe high-bitrate climbing
- explicit high-capacity climbing when stable networks can sustain upper ladder
  renditions
- one-step safe probing to escape low-bitrate traps without oscillation
- fake recovery detection
- latency and queue-pressure guarding when bandwidth alone is misleading
- pre-fade buffer building under repeated drops or rising delay
- low-buffer emergency behavior
- oscillation-aware stability
- short-horizon oracle lookahead for offline labels

The oracle may use future trace samples only to generate offline supervision.
It must never be used as a final evaluated runtime policy.

## 5. Difference from Simple Throughput-Prediction ML

A throughput-prediction ML system estimates future bandwidth and then applies a
heuristic bitrate rule. That can still fail when bandwidth alone is misleading.

This project is positioned around QoE/risk action scoring. The model and runtime
policy should consider:

- expected bitrate utility
- probability or risk of rebuffering
- buffer impact after a candidate decision
- latency and queue-pressure risk
- switch penalty and oscillation risk
- recovery confidence
- fake recovery risk
- recent throughput harmonic mean, median, and coefficient of variation
- jitter, packet-loss, cross-traffic, and queue-delay pressure
- safe capacity and safe headroom relative to the current rendition

The decision target is therefore not "maximize predicted throughput." The
target is "maximize expected QoE under stall and stability constraints."

## 6. Teacher-Policy and Oracle-Label Methodology

The training-only teacher generator is implemented in:

```text
ml/generate_teacher_trajectories.py
```

It currently provides:

- `safe_max_qoe`
- `recovery_aware`
- `stall_avoidance`
- `oscillation_penalty`
- `oracle_lookahead`
- `high_capacity_climb`
- `safe_probe_climb`
- `latency_queue_guard`
- `fake_recovery_guard`
- `prefade_buffer_builder`

Teacher files are written to:

```text
backend/teacher_results
```

They are marked with:

```json
"teacher_policy": true,
"training_only": true
```

This is important for academic validity. Teacher trajectories can be used for
training and label construction, but must not be reported as measured browser
benchmark results.

The dataset can be built from both real measured JSONs and teacher trajectories:

```bash
RESULTS_DIRS="../backend/final_results,../backend/teacher_results" python dataset_builder.py
```

The resulting dataset manifest records teacher-policy provenance.

## 7. QoE and Risk-Aware Action Scoring

The project uses a 0-100 QoE objective, currently identified as:

```text
qoe_0_100_v8_standard
```

The QoE objective is intended to balance:

- bitrate utility
- sustainability relative to throughput
- buffer health
- smoothness / switch penalty
- latency penalty
- strong penalty for real stalls and stall duration

The same objective version must be used consistently by:

- browser/runtime telemetry
- backend experiment summaries
- dataset construction
- training targets
- result comparison scripts

This consistency is part of the contribution: it prevents objective drift where
the model is trained for one reward but evaluated with another.

## 8. Browser Runtime ONNX Deployment

The advanced policy is not only an offline model. It is deployed into the real
browser/HLS runtime through ONNX artifacts copied to:

```text
frontend/public/models/v1
```

This matters scientifically because ABR decisions are evaluated in the
environment where they are used:

- HLS.js playback
- fragment loading
- deterministic loader timing
- real media buffer behavior
- browser telemetry timing
- ONNX Runtime Web inference latency

The project validates feature order, normalization metadata, ONNX input/output
contract, and QoE version with:

```bash
docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py
```

## 9. Reproducibility Protocol

The reproducibility contribution comes from:

- deterministic generated traces
- fixed seeds
- identical trace timelines across algorithms
- Dockerized backend/frontend/ML tooling
- identical CPU/RAM stress configuration per run
- result JSON validation
- dataset manifest generation
- model metadata generation
- archived browser model artifacts
- explicit separation of training-only teacher data from benchmark results

Benchmark result JSONs must come from:

```text
backend/final_results
```

Training-only teacher JSONs must come from:

```text
backend/teacher_results
```

Published evaluation tables must exclude teacher trajectories.

## 10. Honest Claims That Can Be Made Now

The repository can honestly claim the following implemented capabilities:

- real browser/HLS-based ABR evaluation
- deterministic trace generation and replay
- Docker-based experiment execution
- JSON telemetry/result generation
- QoE version consistency checks
- ONNX browser model deployment
- feature-schema and normalization validation
- counterfactual action-score dataset targets
- training-only teacher/oracle trajectory generation
- result validation and comparison scripts

These are system and methodology claims, not performance claims.

## 11. Claims That Cannot Be Made Yet

Do not claim the following until result JSONs prove them:

- advanced ML achieves 30% QoE improvement
- advanced ML beats every baseline on every trace
- advanced ML generalizes to unseen traces
- the approach is superior to all modern ABR methods
- HLS warnings are harmless in every scenario
- the model is publication-ready on performance alone

Also do not report teacher-policy trajectories as benchmark results.

## 12. Evidence Needed Before Scopus Submission

Before writing final publication claims, collect evidence for:

- basic baselines, practical classic algorithms, and `advanced_full` runs under
  identical traces and seeds
- at least one held-out evaluation seed not used for teacher generation or
  training
- per-trace QoE, bitrate, stalls, stall duration, switches, and rebuffer ratio
- inference latency in browser
- HLS warning/fatal-error counts
- model artifact provenance and dataset hash
- validation that no trace/profile/seed features are used by the model
- comparison against the best non-ML comparator, including basic throughput,
  basic buffer, EWMA-throughput, and hybrid buffer-throughput algorithms
- mean and variance across multiple seeds
- failure analysis for traces where advanced loses

The minimum defensible table should include:

- mean QoE
- average bitrate
- average buffer
- stall count
- stall duration
- rebuffer ratio
- switch count
- inference latency
- HLS warnings
- HLS fatal errors
- improvement vs throughput
- improvement vs buffer
- improvement vs best baseline

## 13. Limitations

Current limitations that should be acknowledged:

- deterministic synthetic traces are realistic stress models, not direct
  carrier-network captures
- the HLS ladder has a limited number of bitrate levels
- browser playback and HLS.js behavior can introduce warnings that require
  classification
- teacher policies are engineered supervision, not proof of optimality
- oracle lookahead is valid only offline and must not leak into runtime
- performance superiority is not established until rerun experiments prove it

## 14. Future Work

Future publication-strength improvements include:

- add real-world network trace datasets where licensing permits
- extend the current practical-classic comparator set with additional
  published ABR variants where implementation details are available
- evaluate against sequence-learning ABR methods when an honest
  runtime-compatible implementation is added
- keep the current throughput and buffer baselines documented as enhanced
  classic baselines; see `docs/baseline_fairness.md`
- add confidence intervals over more seeds and trace variants
- add ablation studies for teacher policies and action-value heads
- separate train/validation/test trace families more strictly
- study inference latency and ONNX model size tradeoffs
- classify HLS warnings into harmless nudge events versus playback-impacting
  events

## 15. Suggested Novelty Statement

A conservative novelty statement for a paper draft:

> We present a reproducible browser-based HLS ABR research framework and a
> QoE-aware risk-predictive ML policy that learns bitrate action values from
> measured trajectories and training-only teacher/oracle supervision. Unlike
> throughput-only, buffer-only, or imitation-learning ABR policies, the proposed
> method scores candidate bitrate actions using QoE, rebuffer risk, buffer
> evolution, latency/queue pressure, and switching cost, and deploys the learned
> policy through ONNX Runtime Web inside the browser playback loop. The system
> enforces feature, QoE, model, and result-schema consistency and evaluates all
> algorithms under deterministic Docker-reproducible network and resource
> conditions.

This statement is methodology-focused. Performance numbers should be added only
after the final experiments produce validated result JSONs.
