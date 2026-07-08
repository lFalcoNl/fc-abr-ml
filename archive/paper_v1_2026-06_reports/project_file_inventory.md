# Project File Inventory
Generated: 2026-06-06

## Overview
This inventory covers all important files in the AdaptiveMLStreaming project and their role in the publication.

---

## 1. Main Publication Documents

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `/Makohon_Publishing.docx` | Primary publication manuscript | Final output | YES | YES - Author, ORCID, DOI |
| `/Makohon_Publishing_backup_before_publication_audit.docx` | Backup before audit | Archive | NO | NO |
| `/Makohon_Publishing_backup_before_june6_audit.docx` | Backup before June 6 audit | Archive | NO | NO |
| `/AdaptiveMLStreaming_Scopus_Draft.docx` | Scopus-formatted draft | Draft | NO | YES |
| `/Makohon_Publishing.md` | Markdown companion document | Reference | NO | NO |

---

## 2. HLS Video Playback Source Files

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/index.html` | Main HTML page with HLS player | HLS Layer | YES (described) | NO |
| `frontend/public/js/player/abrController.js` | Main ABR controller intercept | ABR Control | YES (described) | NO |
| `frontend/public/js/core/state.js` | Playback state management | State Collection | YES (described) | NO |
| `frontend/public/js/core/qoe.js` | Frontend QoE computation | QoE Layer | YES | NO |
| `frontend/public/js/core/ui.js` | UI components | UI | NO | NO |
| `word/media/` (inside docx) | Embedded chart images (PNG) | Final output | YES | YES - Figure 13 image missing |

---

## 3. HLS.js Integration

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/public/abr/policyController.js` | Routes ABR decisions to policy | ABR Integration | YES (described) | NO |
| `backend/experiments/server.js` | Node.js HLS streaming server | HLS Server | YES (described) | NO |
| `backend/hls/` | HLS video segments for streaming | HLS Content | NO | NO |

---

## 4. Playback State Collection

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/public/js/core/state.js` | Per-second telemetry collection | State Collection | YES | NO |
| `docs/realtime_telemetry_contract.md` | Telemetry field definitions | Documentation | NO | NO |
| `scripts/validate_realtime_telemetry_contract.js` | Validates telemetry fields | Validation | NO | NO |

---

## 5. Throughput Measurement

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/public/abr/advancedPolicy.js` | Throughput feature extraction | Feature Layer | YES | NO |
| `frontend/public/abr/enhanced/throughputPolicy.js` | EWMA Throughput ABR | Algorithm | YES | NO |
| `backend/experiments/server.js` | Deterministic loader timing | Measurement | NO | NO |

---

## 6. Buffer Tracking

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/public/js/core/state.js` | Buffer level sampling | Buffer Layer | YES | NO |
| `backend/experiments/qoe.js` | Buffer score in QoE formula | QoE Layer | YES | NO |

---

## 7. Stall Detection

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/public/js/core/state.js` | Stall detection via currentTime | Stall Detection | YES | NO |
| `stall_validation_report.md` | Stall annotation validation | Validation | YES | NO |

---

## 8. ABR Decision Logic

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/public/abr/policyController.js` | Routes decisions to policy | ABR Control | YES | NO |
| `frontend/public/abr/advancedPolicy.js` | Proposed ML ABR main policy | Proposed Method | YES | NO |
| `frontend/public/abr/mlRuntime.js` | ONNX runtime inference | ML Inference | YES | NO |
| `frontend/public/abr/workerRuntime.js` | Web Worker for ML | ML Runtime | NO | NO |
| `backend/experiments/qoe.js` | QoE formula implementation | QoE Layer | YES | NO |

---

## 9. Practical Rule-Based ABR Algorithms

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/public/abr/enhanced/throughputPolicy.js` | EWMA Throughput ABR (ewma_throughput) | Baseline | YES | NO |
| `frontend/public/abr/enhanced/bufferPolicy.js` | Hybrid Buffer Throughput ABR | Baseline | YES | NO |
| `frontend/public/abr/throughputPolicy.js` | Basic throughput policy | Basic baseline | NO | NO |
| `frontend/public/abr/bufferPolicy.js` | Basic buffer policy | Basic baseline | NO | NO |

---

## 10. Proposed QoE Aware ML ABR

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/public/abr/advancedPolicy.js` | Main proposed policy | Proposed Method | YES | NO |
| `frontend/public/abr/mlRuntime.js` | ONNX inference integration | ML Runtime | YES | NO |
| `ml/advanced_lstm.onnx` | Exported ONNX model | Model | YES | NO |
| `ml/normalization.json` | Feature normalization schema | Feature Layer | YES | NO |

---

## 11. ML Runtime Inference

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `frontend/public/abr/mlRuntime.js` | Browser ONNX Runtime Web inference | ML Inference | YES | NO |
| `frontend/public/abr/rlWorker.js` | Web Worker thread for inference | ML Runtime | NO | NO |
| `ml/advanced_lstm.onnx` | ONNX model (schema abr_lstm_v7, input [batch,10,44]) | Model | YES | NO |
| `frontend/public/models/v1/` | Deployed browser model artifacts | Deployment | NO | NO |

---

## 12. Dataset Generation

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `ml/dataset_builder.py` | Builds NPZ dataset from JSON results + teachers | Dataset Build | YES | NO |
| `ml/generate_teacher_trajectories.py` | Generates training-only teacher data | Teacher Layer | YES | NO |
| `backend/experiments/traces/generate_traces.py` | Generates deterministic 120s network traces | Trace Gen | YES | NO |
| `backend/experiments/traces/validate_traces.py` | Validates trace format | Validation | NO | NO |
| `ml/abr_dataset.npz` | Compressed training dataset (171 MB) | Dataset | YES | NO |
| `ml/dataset_manifest.json` | Dataset metadata and file list | Dataset | NO | NO |

---

## 13. Training Scripts

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `ml/train_models.py` | LSTM model training and ONNX export | Training | YES | NO |
| `ml/shared/qoe.py` | Python QoE metric | Training | NO | NO |
| `scripts/run_ablation_study.sh` | Ablation variant training | Ablation | YES (described) | NO |
| `scripts/run_full_research_pipeline.sh` | Full pipeline execution | Pipeline | NO | NO |

---

## 14. Model Export Files

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `ml/advanced_lstm.onnx` | ONNX exported model (1.3 MB) | Export | YES | NO |
| `ml/best_model.pt` | PyTorch checkpoint (2.1 MB) | Training | NO | NO |
| `ml/training_metrics.json` | Training history per epoch | Training | YES | NO |
| `ml/best_metrics.json` | Best epoch metrics | Training | YES | NO |
| `ml/model_metadata.json` | Model version and provenance | Export | NO | NO |

---

## 15. Experiment Runner Scripts

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `backend/experiments/runner.js` | Puppeteer headless browser runner | Experiment | YES | NO |
| `backend/experiments/researchRunner.js` | Research-mode runner variant | Experiment | NO | NO |
| `backend/experiments/config.js` | Experiment configuration | Experiment | NO | NO |
| `scripts/run_research_from_zero.sh` | Full experiment execution script | Experiment | NO | NO |
| `scripts/run_local_ml_pipeline.sh` | Local ML pipeline | Experiment | NO | NO |

---

## 16. JSON Result Logs

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `backend/final_results_combined_guarded/` | 202 validated JSON files (guarded) | Results | YES | NO |
| `backend/recomputed_scopus_v7/` | Recomputed v7 results (202 files) | Results | YES | NO |
| `scopus_legit_files/advanced_best_by_seed_v5/` | Best ML results per seed (source for paper) | Results | YES | NO |
| `scopus_json/` | Reference result archive for baselines | Results | YES | NO |
| `results/current_publication_evidence_multiseed.json` | Multi-seed publication evidence | Evidence | YES | NO |

---

## 17. Chart Generation Scripts

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `scripts/generate_publication_charts.py` | Generates PNG charts from JSON data | Chart Gen | YES | NO |
| `scripts/build_scopus_publication_full.py` | Full Scopus publication generation (130 KB) | Publication | YES | NO |
| `scripts/final_publication_audit_update.py` | Final audit and update (108 KB) | Audit | YES | NO |
| `scripts/write_publication_audit_reports.js` | Audit report generation | Audit | NO | NO |

---

## 18. Generated Chart Files

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `charts/final/01_overall_qoe_by_difficulty.png` | Figure 1 | Charts | YES | NO |
| `charts/final/02_qoe_improvement_vs_best_classic.png` | Figure 2 | Charts | YES | NO |
| `charts/final/03_scenario_qoe_comparison.png` | Figure 3 | Charts | YES | NO |
| `charts/final/04_average_bitrate_by_trace.png` | Figure 4 | Charts | YES | NO |
| `charts/final/05_stall_duration_by_trace.png` | Figure 5 | Charts | YES | NO |
| `charts/final/06_stall_events_by_trace.png` | Figure 6 | Charts | YES | NO |
| `charts/final/07_buffer_stability_by_trace.png` | Figure 7 | Charts | YES | NO |
| `charts/final/08_switching_by_trace.png` | Figure 8 | Charts | YES | NO |
| `charts/final/09_positive_metric_pentagon.png` | Figure 9 | Charts | YES | NO |
| `charts/final/10_decision_1_competing_video_call_7_panel.png` | Figure 10 | Charts | YES | NO |
| `charts/final/10_decision_2_docsis_bufferbloat_upload_123_panel.png` | Figure 11 | Charts | YES | NO |
| `charts/final/10_decision_3_competing_video_call_42_panel.png` | Figure 12 | Charts | YES | NO |
| `charts/final/10_decision_4_competing_video_call_999_panel.png` | Figure 13 | Charts | YES - MISSING from docx | YES - INSERT BEFORE SUBMISSION |

---

## 19. Chart Data Files

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `charts/data/01_overall_qoe_by_difficulty_data.json` | Figure 1 data | Chart Data | YES | NO |
| `charts/data/02_qoe_improvement_vs_best_classic_data.json` | Figure 2 data | Chart Data | YES | NO |
| `charts/data/03_scenario_qoe_comparison_data.json` | Figure 3 data | Chart Data | YES | NO |
| `charts/data/04_average_bitrate_by_trace_data.json` | Figure 4 data | Chart Data | YES | NO |
| `charts/data/05_stall_duration_by_trace_data.json` | Figure 5 data | Chart Data | YES | NO |
| `charts/data/06_stall_events_by_trace_data.json` | Figure 6 data | Chart Data | YES | NO |
| `charts/data/07_buffer_stability_by_trace_data.json` | Figure 7 data | Chart Data | YES | NO |
| `charts/data/08_switching_by_trace_data.json` | Figure 8 data | Chart Data | YES | NO |
| `charts/data/09_positive_metric_pentagon_data.json` | Figure 9 data | Chart Data | YES | NO |
| `charts/data/10_decision_1_competing_video_call_7_panel_data.json` | Figure 10 data | Chart Data | YES | NO |
| `charts/data/10_decision_2_docsis_bufferbloat_upload_123_panel_data.json` | Figure 11 data | Chart Data | YES | NO |
| `charts/data/10_decision_3_competing_video_call_42_panel_data.json` | Figure 12 data | Chart Data | YES | NO |
| `charts/data/10_decision_4_competing_video_call_999_panel_data.json` | Figure 13 data | Chart Data | YES | NO |

---

## 20. Existing Reports and Markdown Files

| File Path | Purpose | Stage | Used in Paper | Manual Review |
|---|---|---|---|---|
| `cleaned_results_summary.json` | Aggregated result metrics per algorithm/scenario | Results | YES | NO |
| `advisor_review_evidence_matrix.json` | Evidence-to-claim mapping | Evidence | NO | NO |
| `result_provenance.json` | Source map and file provenance | Evidence | NO | NO |
| `scenario_improvement_report.json` | Improvement by scenario | Results | YES | NO |
| `bitrate_distribution_report.json` | Bitrate level distribution | Results | NO | NO |
| `stall_validation_report.md` | Stall annotation validation | Validation | YES | NO |
| `data_consistency_review.md` | Data integrity review | Validation | YES | NO |
| `internal_validation_notes.md` | Internal validation findings | Validation | NO | NO |
| `decision_timeframe_selection.md` | Decision window selection rules | Charts | YES | NO |
| `chart_audit_report.md` | Chart generation audit | Audit | NO | NO |
| `algorithm_naming_audit.md` | Algorithm naming validation | Audit | NO | NO |
| `formulas.md` | QoE formula documentation | Methods | YES | NO |
| `pseudocode.md` | Algorithm pseudocode | Methods | YES | NO |
| `RESEARCH_PIPELINE.md` | Research workflow documentation | Pipeline | NO | NO |
| `RESEARCH_PLATFORM.md` | Platform architecture documentation | Architecture | NO | NO |
| `CODEX_HANDOFF_2026-06-06.md` | Project handoff notes | Project | NO | NO |
| `publication_readiness_checklist.md` | Publication readiness tracking | Publication | NO | NO |
| `docs/ablation_study.md` | Ablation study design | Methods | YES (described) | NO |
| `docs/algorithm_comparison.md` | Algorithm grouping strategy | Methods | NO | NO |
| `docs/baseline_fairness.md` | Baseline fairness notes | Methods | NO | NO |
| `docs/evaluation_protocol.md` | Evaluation methodology | Methods | YES | NO |
| `docs/feature_schema.md` | ML feature definitions | ML | YES | NO |
| `docs/ml_pipeline.md` | ML training pipeline | ML | YES | NO |
| `docs/realtime_telemetry_contract.md` | Telemetry data format | ML | NO | NO |
| `docs/research_novelty.md` | Novel research contributions | Methods | NO | NO |
| `docs/runbook.md` | Operational runbook | Operations | NO | NO |
| `docs/scopus_claims.md` | Claims for Scopus publication | Publication | NO | NO |
| `docs/trace_design.md` | Network trace design | Experiment | YES | NO |
