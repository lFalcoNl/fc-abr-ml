# The comparison roster, and why each member is faithful

Every baseline here is meant to be the published algorithm at a defensible
setting, not a convenient version of it. Two of them were not, and the record
of what changed is kept so a reviewer can check the claim rather than trust it.

All six run on identical episodes, see the same causal state, and are scored by
the same committed scorer. The two learned baselines train on the same trace
distribution as the controller, synthetic and real alike.

## EWMA / rate-based  (`policy/classics.py::EWMAPolicy`)

Reference: the throughput rule as deployed in dash.js.

Estimate sustainable goodput as the **harmonic mean** of a sliding window of
recent segment throughputs, scale by a bandwidth safety factor, take the
highest rung underneath.

| parameter | value | why |
|---|---|---|
| `window` | 5 segments | dash.js default range |
| `safety` | 0.9 | dash.js `bandwidthSafetyFactor` default |

Previously an arithmetic EWMA with `alpha = 0.25` and a 0.85 discount. The
harmonic mean is the standard choice in this literature precisely because it is
dominated by the slow samples, which is the right bias for a bound on what a
link will deliver; an arithmetic mean over-weights fast samples and makes the
rule look more reckless than the deployed one is.

**Measured effect of the correction: QoE at mu = 16 rose from 1.999 to 3.813.**

## BOLA  (`policy/classics.py::BOLAPolicy`)

Reference: Spiteri, Urgaonkar, Sitaraman, "BOLA: Near-Optimal Bitrate Adaptation
for Online Videos", IEEE INFOCOM 2016, and the dash.js `BolaRule`
implementation.

Choose the rung maximising `(Vp * (u_m + gp) - N) / S_m`, with `N` the buffer in
**segments**, `S_m` the segment size, and `u_m = ln(S_m / S_0) + 1` so the
lowest rung has utility 1. `gp` and `Vp` follow from the paper's two boundary
conditions: lowest rung at an empty buffer, highest at a full one.

| parameter | value | why |
|---|---|---|
| buffer target | `ladder.buffer_cap_s` (15 s) | derived, not hardcoded |
| `gp` | `(u_max - 1) / (N_target - 1)` | boundary conditions |
| `Vp` | `1 / gp` | boundary conditions |
| `safety` | 0.9 | dash.js safeguard |

Two defects, both of which made it a strawman:

1. It mixed units. The derivation is in segments; the code used seconds and took
   its buffer target from a hardcoded 12 s against a 15 s capacity, so `V` was
   calibrated to demand the top rung at a buffer the player reaches routinely.
   On a 5 Mb/s channel at a 12 s buffer it selected the 16 Mb/s rung.
2. It had no throughput safeguard. The deployed dash.js rule caps the Lyapunov
   choice by what measured throughput supports, which Spiteri et al. describe in
   Section VI as necessary in practice. Without it, at a full buffer on a
   1 Mb/s link the rule selected a segment that takes 64 s to fetch and stalls
   for 49 s.

**Measured effect: QoE at mu = 16 rose from -12.617 to +4.003, a swing of 16.6.**
The previously published "+17.343 over BOLA" was a margin over broken code; the
honest margin against the canonical rule is +0.608.

Note on regime: this testbed's 15 s buffer is 3.75 segments, which is small for
BOLA's design (the paper targets buffers of tens of seconds). That is a property
of the testbed, stated rather than corrected, and it applies equally to every
controller.

## RobustMPC  (`policy/classics.py::RobustMPCPolicy`)

Reference: Yin, Jindal, Sekar, Sinopoli, "A Control-Theoretic Approach for
Dynamic Adaptive Video Streaming over HTTP", ACM SIGCOMM 2015.

Forecast throughput as the harmonic mean of the recent window divided by
`1 + max_error`, where `max_error` is the largest relative prediction error over
that window; this division is what makes it *Robust*. Then optimise the linear
QoE over bitrate sequences across the horizon, simulating the buffer through the
environment's own recursion, play the first rung, re-plan next segment.

| parameter | value | why |
|---|---|---|
| `horizon` | 5 segments | `policy.horizon`, the paper's setting |
| `mu` | 16 = R_max | Yin et al.'s own prescription, and the same objective the controller's teacher and model selection use |
| buffer grid | 0.25 s | DP discretisation; finer than the effect being measured |

Previously a 12-line rate rule: harmonic mean times a constant 0.9, highest rung
underneath. It never read `state.buffer_s`, never enumerated a plan and never
optimised QoE, which made it the only roster member blind to the buffer.

**Measured effect: its QoE rose from 3.818 to 3.884, and our margin over it fell
from +0.792 to +0.727 while the scenarios won rose from 44/80 to 57/80 and the
adjusted p improved from 0.0039 to below 1e-4.** The real planner is stronger and
far steadier; the stub's buffer-blindness inflated the margin while weakening the
significance.

Five tests in `tests/unit/test_robustmpc.py` pin the properties that distinguish
a planner from a rate rule, so the stub cannot return unnoticed.

## Pensieve  (`policy/pensieve.py`, `training/pensieve_rl.py`)

Reference: Mao, Netravali, Alizadeh, "Neural Adaptive Video Streaming with
Pensieve", ACM SIGCOMM 2017.

Canonical input encoding (past throughput and download-time convolutions, next
chunk sizes, buffer / remaining / last-bitrate scalars), A2C with entropy
annealing, deterministic at evaluation, no safety layer.

| parameter | value |
|---|---|
| updates | 20000 (was 5000) |
| learning rate | 3e-4 |
| entropy | annealed 0.5 to 0.05 |
| seeds | 7, 42, 123, best on validation |

It was stopped mid-climb: best validation QoE was 3.827 at update 5000 of 5000.
At 20000 updates it reaches **4.319** with entropy still healthy at 1.68. An
earlier run that collapsed (entropy 0.015, validation frozen at 0.708) was
discarded and is not the deployed instance.

## Comyco-style imitation  (`training/comyco_il.py`)

Reference: Huang, Zhang, Zhou, Li, Liu, "Comyco: Quality-Aware Adaptive Video
Streaming via Imitation Learning", ACM Multimedia 2019.

An unconstrained true-future lookahead expert labels every state the learner
visits; the policy trains by cross-entropy on those labels with dataset
aggregation. Same input encoding as Pensieve, so the two learned baselines
differ by learning paradigm rather than by feature access.

| parameter | value |
|---|---|
| DAgger rounds | 20 (was 6) |
| epochs per round | 8 |
| exploration | 0.15, decayed per round |
| seeds | 7, 42, 123, best on validation |

It too was stopped mid-climb at round 6. At 20 rounds it reaches **-1.549**
validation QoE and plateaus there, oscillating rather than climbing. That is a
real property of the method in this substrate, not undertraining: an imitator of
an unconstrained clairvoyant expert inherits the expert's aggression without its
foresight, and pays for it in rebuffering.

## What is still an open fairness question

The testbed's 15 s buffer cap is small relative to what BOLA and, to a lesser
extent, Pensieve were designed for. It is applied identically to every
controller including ours, so no comparison is biased by it, but a reviewer
should know that a larger buffer would likely favour the buffer-based rules more
than it favours the certificate.
