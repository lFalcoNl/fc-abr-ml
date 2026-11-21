> **⚠️ STALE — DO NOT CITE (banner added 2026-07-15, audit finding C-M4).**
> This is an early claim-language scratch from a superseded roster/metric era
> (references `backend/final_results`, seeds 42/7/123/999). It does **not** describe
> the canonical papers. For current, verified claim language use the canonical
> manuscripts and their READMEs: `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx`
> (8-seed, 9/10) and the FINAL_20260617 twins (4-seed, 10/10), plus
> `scopus/README.md`, `REPRODUCE.md`, and `_work/audit_full_20260715/`. Kept for
> provenance only.

# Scopus Claim Draft

This document defines cautious publication-safe claim language. It must be
updated from fresh validated result JSON files before any performance claim is
used in a paper.

## Evidence Source

The intended evidence source is:

```text
backend/final_results
```

The machine-readable summaries should be generated from those files as:

```text
results/current_publication_evidence.json
```

Validation commands used:

```bash
node scripts/validate_result_files.js backend/final_results
REQUIRED_ALGORITHMS=throughput_basic,buffer_basic,ewma_throughput,hybrid_buffer_throughput,advanced_full \
  node scripts/validate_publication_evidence.js backend/final_results
node scripts/analyze_final_results.js backend/final_results
node scripts/analyze_algorithm_groups.js backend/final_results
node scripts/analyze_hls_control_attribution.js backend/final_results
```

Do not write validation status by hand. Copy it from the validator outputs.

## Current Measured Result

No fixed performance numbers are embedded here. Fill this section only after
the current `backend/final_results` folder contains a complete comparable
matrix and the validation commands above pass.

## Claim We Can Make Now

The following claim is allowed only after the complete matrix validates:

> In a deterministic 10-scenario HLS benchmark using the same seed, playback
> duration, QoE objective, telemetry schema, and player-control configuration
> for all algorithms, the proposed Advanced-full policy was compared with basic
> throughput, basic buffer, EWMA-throughput, and hybrid buffer-throughput
> comparators. All reported improvement values are computed from validated JSON
> outputs.

Add concrete percentages only from measured validator outputs.

## Scopus-Safe Novelty Claim

A defensible novelty statement for the paper draft:

> This work proposes a telemetry-rich QoE-aware risk-predictive ABR method for
> browser-based HLS streaming. Unlike throughput-only and buffer-only heuristics,
> the proposed policy evaluates bitrate decisions using runtime network,
> playback, buffer, latency, queue-pressure, HLS warning, and QoE-state signals.
> Unlike simple imitation-learning ABR, the pipeline is designed around
> teacher-guided action-value learning, where candidate bitrate actions are
> scored by expected QoE and rebuffer risk rather than by copying historical
> baseline choices. The method is deployed through ONNX Runtime Web inside a real
> HLS.js playback loop and evaluated with deterministic Docker-reproducible
> traces and validated JSON telemetry.

## Performance Claim For Draft Paper

Use this wording only after a fresh comparable matrix proves it:

> Under the measured benchmark matrix, the proposed Advanced-full method was
> evaluated against basic throughput, basic buffer, EWMA-throughput, and hybrid
> buffer-throughput comparators under identical traces, seeds, duration,
> startup rules, stress settings, and QoE formula. Reported improvement values
> are computed only from validated JSON result files.

Add percentage claims only after `scripts/analyze_algorithm_groups.js` and
`scripts/validate_publication_evidence.js` confirm the same profiles, seeds,
and algorithm matrix.

## Claims Not Yet Allowed

Do not claim yet:

- the method is statistically superior across random seeds;
- the method generalizes to all unseen network traces;
- the method outperforms all modern ABR methods;
- the observed percentage improvements will hold on real carrier traces;
- the system is final Scopus-ready on performance evidence alone.

## Evidence Needed Before Final Submission

Before making a final Scopus performance claim, run:

- at least four seeds, for example `42,7,123,999`;
- the full 10-trace matrix for `throughput_basic`, `buffer_basic`,
  `ewma_throughput`, `hybrid_buffer_throughput`, and `advanced_full`;
- the same QoE version, startup rules, stress schedule, and HLS control rules;
- result validation, HLS attribution validation, and comparison generation;
- confidence intervals or at least mean and standard deviation by difficulty;
- an ablation study showing the value of telemetry-rich risk scoring and
  teacher-guided action-value learning.

Recommended full validation command:

```bash
ALGORITHMS=throughput_basic,buffer_basic,ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=42,7,123,999 \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
RUN_DURATION_SEC=0 \
LIVE_TABLE=1 \
REQUIRE_PUBLICATION_EVIDENCE=0 \
docker compose run --rm --service-ports adaptive-ml-runner
```

Then validate:

```bash
REQUIRED_SEEDS=42,7,123,999 REQUIRED_ALGORITHMS=throughput_basic,buffer_basic,ewma_throughput,hybrid_buffer_throughput,advanced_full node scripts/validate_publication_evidence.js backend/final_results
node scripts/validate_result_files.js backend/final_results
node scripts/analyze_final_results.js backend/final_results
node scripts/analyze_hls_control_attribution.js backend/final_results
```

## Suggested Paper Title

Telemetry-Rich QoE-Aware Risk-Predictive Adaptive Bitrate Streaming for
Browser-Based HLS Under Deterministic Reproducible Network Stress

## Suggested Contribution Bullets

1. A browser-runtime HLS ABR system where the custom algorithms, not HLS.js
   default ABR, control bitrate decisions.
2. A telemetry-rich runtime state for ABR that includes throughput, buffer,
   latency, queue pressure, jitter, packet loss, HLS warnings, switching history,
   and QoE trajectory.
3. A risk-predictive action-scoring policy that balances expected QoE,
   rebuffer risk, switch cost, and buffer reserve.
4. A teacher-guided action-value learning pipeline designed to avoid pure
   imitation of throughput or buffer baselines.
5. A deterministic Docker evaluation framework with reproducible traces,
   validated result JSONs, model-contract checks, and HLS-control attribution.

## Publication Risk Notes

Single-seed evidence should be treated as preliminary even when it looks
promising.
The largest publication risk is overclaiming before multi-seed evidence exists.
The second risk is that deterministic traces, while realistic stress models, are
not the same as real carrier/network captures. The paper should present them as
controlled reproducible stress scenarios and, if possible, add external traces
or trace variants as future validation.
