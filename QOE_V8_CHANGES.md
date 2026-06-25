# QoE v8 (`qoe_0_100_v8_standard`) — what changed and why

Date: 2026-06-06. Supersedes `qoe_0_100_v7_balanced_opportunity`.

## Motivation

v7 was *too aggressive and unpredictable*:

1. **Per-step QoE had hard ceilings** — `min(qoe, 36/68)` for low bitrate and
   `min(qoe, 25/45/58)` for low-buffer-under-pressure. These discontinuities
   made the objective non-smooth and hard to reason about.
2. **The session/gate metric was engineered around the proposed policy.** It
   combined ~12 terms including a *safe-upgrade-opportunity-capture reward*, a
   *safe-lowest hoarding penalty*, an *unsustainable-high-quality penalty*, and
   a *recovery-responsiveness* term. Several of these penalise exactly the
   behaviours classic throughput/buffer ABR exhibits, so the headline "+30/70%"
   was partly a property of the metric, not of the policy. A neutral cross-check
   (`scripts/standard_qoe_crosscheck.py`) confirmed the medium-trace advantage
   does not survive a standard linear QoE.

## What v8 is

A clean, monotone, literature-grade objective with only the three universally
accepted QoE components and **no method-specific terms**:

**Per-step** (`backend/experiments/qoe.js::computeQoE`,
`ml/shared/qoe.py::compute_qoe` — kept byte-for-byte equivalent):
- perceptual bitrate quality (dominant), continuous
- continuous sustainability + buffer + latency shaping (no cliffs)
- smooth switch penalty, smooth stall penalty
- **all `Math.min` ceilings removed**; quality weight raised 0.62→0.70 so low
  bitrate still lands near the old cap (≈36) without a discontinuity.

**Session / gate** (`computePublicationQoE`):
```
QoE = 100 * mean_quality  -  stall_penalty  -  switch_penalty  -  fatal_penalty
stall_penalty  = min(90, 15*stalls + 75*(1 - exp(-stall_seconds/5)))   # stalls dominate
switch_penalty = min(15, switches_per_minute * 1.5)
```
No buffer reward, no opportunity capture, no hoarding/unsustainable penalties.
All diagnostic fields (percent_time_at_707, buffer exposure, opportunity counts)
are still emitted for analysis but no longer move the headline score.

Sanity ladder (validated by `scripts/validate_qoe_sanity.js`):
707→15.6, 1390→30.9, 3937→66.5, 7435→100; an 8 s stall on a top-quality run
scores 25.1 (below steady 1390), a 2 s stall scores 60.3.

## Consistency

- JS and Python per-step QoE produce identical values (verified).
- Training reward and counterfactual action labels in `ml/dataset_builder.py`
  use `ml/shared/qoe.py`, so **the training objective now equals the evaluation
  objective**. The dataset and model must be rebuilt/retrained for the model to
  be optimised for v8 (see commands in the handoff).
- Result field names `qoe_0_100_v7_balanced_opportunity` and
  `qoe_0_100_v6_publication` are still emitted (= the v8 value) so existing
  readers/gate scripts keep working; the new canonical field is
  `qoe_0_100_v8_standard`.

## Honest expectation (read before running)

v8 is bitrate-quality-dominant (as all defensible QoE models are). On **hard**
traces where classics stall, Advanced wins decisively under v8. On **medium**
traces where classics barely stall, Advanced will only reach +30% if the
retrained policy delivers *higher average bitrate while staying stall-free* —
i.e. it must stop being over-conservative, not rely on the metric. If, after
retraining, medium +30% is still not met under v8, the scientifically correct
response is to **reframe the contribution as robust stall/stability-aware ABR
under adversarial conditions** (where the win is metric-independent), not to
re-introduce the engineered v7 terms.
