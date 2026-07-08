# Data Sample Volume Report
Generated: 2026-06-06

All counts verified from project files. Sources cited for each value.

---

## 1. JSON Result File Counts

| Metric | Value | Source |
|---|---|---|
| Total JSON result files (all archives) | 11,045+ | File system inspection |
| JSON files in final comparison set | 120 | `data_consistency_review.md`, `bitrate_distribution_report.json` |
| JSON files per algorithm | 40 | `bitrate_distribution_report.json` |
| JSON files parsed successfully | 120 | `data_consistency_review.md` (0 quarantined) |
| JSON files quarantined or excluded | 0 | `data_consistency_review.md` |
| Reason for exclusions | None — all 120 passed validation | `data_consistency_review.md` |

---

## 2. Algorithm and Scenario Counts

| Metric | Value | Source |
|---|---|---|
| Algorithms in final comparison | 3 | `algorithm_naming_audit.md` |
| Algorithm 1 | Proposed QoE Aware ML ABR | `algorithm_naming_audit.md` |
| Algorithm 2 | EWMA Throughput ABR | `algorithm_naming_audit.md` |
| Algorithm 3 | Hybrid Buffer Throughput ABR | `algorithm_naming_audit.md` |
| Network scenarios evaluated | 10 | `scenario_improvement_report.json` |
| Easy scenarios | 2 (Stable Wi-Fi, Office Wi-Fi) | `cleaned_results_summary.json` |
| Medium scenarios | 3 (Home evening, Fake recovery, LTE/5G handover) | `cleaned_results_summary.json` |
| Hard scenarios | 5 (Train tunnel, Stadium collapse, DOCSIS bloat, Video call, Starlink) | `cleaned_results_summary.json` |
| Random seeds evaluated | 4 (seeds 7, 42, 123, 999) | `ml/model_metadata.json`, `Makohon_Publishing.md` |
| Valid algorithm-scenario comparisons | 30 (3 algorithms x 10 scenarios) | Computed |
| Valid algorithm-scenario-seed combinations | 120 (3 x 10 x 4) | Computed |

---

## 3. Timeline and Playback Record Counts

| Metric | Value | Source |
|---|---|---|
| Experiment duration per run | 120 seconds | `docs/evaluation_protocol.md`, `docs/runbook.md` |
| Timeline samples per run | 120 (1 per second) | `docs/realtime_telemetry_contract.md` |
| Total timeline records in dataset | 14,400 (120 files × 120 samples) | Computed |
| Features per telemetry sample (runtime) | 44 features | `ml/dataset_manifest.json` |
| ML input window size | 10 samples (10 × 44 per inference) | `ml/dataset_manifest.json` |
| Temporal feature windows per run | ~110 (10-sample slide over 120-sample run) | Computed |
| Total temporal feature windows | ~13,200 (120 runs × ~110 windows) | Computed (approximate) |

---

## 4. Training and Validation Sample Counts

| Metric | Value | Source |
|---|---|---|
| Training dataset file | `ml/abr_dataset.npz` (171 MB) | File inspection |
| Dataset schema version | abr_lstm_v7 | `ml/dataset_manifest.json` |
| QoE objective version | qoe_0_100_v7_balanced_opportunity | `ml/dataset_manifest.json` |
| Training split | 90% training, 10% validation | `ml/dataset_manifest.json` |
| Split policy | Grouped by trace profile and seed | `ml/dataset_manifest.json` |
| Training sources | benchmark JSON files + teacher trajectory JSON files | `ml/dataset_manifest.json` |
| Teacher policies used | 10 (safe_max_qoe, recovery_aware, stall_avoidance, oscillation_penalty, oracle_lookahead, and others) | `docs/ml_pipeline.md`, `RESEARCH_PLATFORM.md` |
| Exact training sample count | Not available in current project files (requires reading npz) | `ml/abr_dataset.npz` |
| Exact validation sample count | Not available in current project files (requires reading npz) | `ml/abr_dataset.npz` |

---

## 5. ML Training Metrics

| Metric | Value | Source |
|---|---|---|
| Training epochs completed | 10 | `ml/training_metrics.json` |
| Best epoch | Epoch 9 (0-indexed) | `ml/best_metrics.json` |
| Validation loss at epoch 1 | 22.45 | `ml/training_metrics.json` |
| Validation loss at best epoch | 1.51 | `ml/best_metrics.json` |
| Train loss at best epoch | 10.61 | `ml/best_metrics.json` |
| Value rank accuracy at best epoch | 94.66% | `ml/best_metrics.json` |
| Policy rank accuracy at best epoch | 95.76% | `ml/best_metrics.json` |
| Throughput MAE (epoch 1→9) | 0.166 → 0.113 kbps | `ml/training_metrics.json` |
| RTT MAE (epoch 1→9) | 0.181 → 0.123 ms | `ml/training_metrics.json` |
| Collapse accuracy range | 67-73% | `ml/training_metrics.json` |
| Per-epoch training time | ~27-31 seconds | `ml/training_metrics.json` |

---

## 6. Statistical Coverage

| Metric | Value | Source |
|---|---|---|
| Repeated runs per seed | 1 (single run per algorithm-scenario-seed) | `data_consistency_review.md` |
| Repeated runs available for statistics | NO | `data_consistency_review.md` |
| Mean values reported | YES (four-seed mean = mean over 4 seeds) | `cleaned_results_summary.json` |
| Standard deviation across seeds | Requires manual calculation from per-seed JSON files | NEEDS MANUAL REVIEW |
| Confidence intervals available | NO (single run per seed, no repeated sampling) | NEEDS MANUAL REVIEW |
| Random seed variance coverage | 4 seeds provide modest variance coverage | Accepted limitation |

---

## 7. Chart and Table Counts

| Metric | Value | Source |
|---|---|---|
| Chart data JSON files generated | 13 | `charts/data/` directory |
| Chart PNG files generated | 14 (includes 4 decision panels) | `charts/final/` directory |
| Charts in final paper (Figures) | 13 (Figures 1-13) | Document inspection |
| Charts with image embedded in docx | 12 (Figure 13 image missing) | Document XML inspection |
| Tables in final paper | 10 (Tables 1-10) | Document inspection after June 6 update |
| Chart data rows (quantitative) | 10 (scenarios) or 3 (difficulty groups) per chart | Chart data files |
| Decision window charts | 4 (Figures 10-13) | `decision_timeframe_selection.md` |
| Decision window total time coverage | 100 seconds (4 × 25-second windows) | `decision_timeframe_selection.md` |

---

## 8. Missing Data Items

| Item | Status | Action |
|---|---|---|
| Exact training sample count | Not available — requires loading `ml/abr_dataset.npz` | NEEDS MANUAL REVIEW |
| Exact validation sample count | Not available — requires loading `ml/abr_dataset.npz` | NEEDS MANUAL REVIEW |
| Per-seed standard deviation across repeated runs | Not available — single run per seed | Acknowledged as limitation |
| Figure 13 PNG image | File exists at `charts/final/10_decision_4_competing_video_call_999_panel.png` but not embedded in docx | Insert before submission |
| Author name, ORCID, DOI | Placeholder text in document | NEEDS MANUAL REVIEW |
