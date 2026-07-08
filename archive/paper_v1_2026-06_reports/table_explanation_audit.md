# Table Explanation Audit Report
Generated: 2026-06-06

All tables verified against real project data files.

---

## Table 1 — Main Novelty Components

| Field | Detail |
|---|---|
| Table number | Table 1 |
| Table title | Main novelty components of the proposed research system |
| Paper section | Research Contribution and Novelty |
| Data source | Research design; verified against `docs/research_novelty.md` and `docs/ablation_study.md` |
| Rows | 5 novelty components + header |
| Columns | Novelty component, Implemented mechanism, Scientific role |
| Metrics included | Qualitative: component descriptions, mechanisms, roles |
| Values verified | YES — against `docs/ablation_study.md`, `docs/ml_pipeline.md`, source code |
| Caption | Table 1. Main novelty components of the proposed research system. |
| Explanation paragraph | In section body text (Research Contribution and Novelty) |
| Main conclusion | System contributes QoE-aware action-value scoring, telemetry-rich state, teacher-guided training, browser ONNX deployment, and auditable evaluation |
| Limitation | Components are described at design level; ablation study results would strengthen quantitative evidence |
| Values verified | YES |
| Manual review needed | NO |

---

## Table 2 — Policy Definitions

| Field | Detail |
|---|---|
| Table number | Table 2 |
| Table title | Policy definitions used in the final comparison |
| Paper section | Proposed Method |
| Data source | `docs/baseline_fairness.md`, `algorithm_naming_audit.md` |
| Rows | 3 policies + header |
| Columns | Policy, Inputs, Decision rule |
| Metrics included | Qualitative: policy description and inputs |
| Values verified | YES — against `docs/baseline_fairness.md` and source files |
| Caption | Table 2. Policy definitions used in the final comparison. |
| Explanation paragraph | In body text (Proposed Method section) |
| Main conclusion | Three distinct policies representing rule-based and ML-based approaches |
| Limitation | Does not quantify decision complexity or computational cost |
| Values verified | YES |
| Manual review needed | NO |

---

## Table 3 — Runtime Telemetry Feature Groups

| Field | Detail |
|---|---|
| Table number | Table 3 |
| Table title | Runtime telemetry groups used by the proposed policy |
| Paper section | Telemetry Feature Design |
| Data source | `ml/normalization.json`, `ml/dataset_manifest.json`, `docs/feature_schema.md` |
| Rows | 5 feature groups + header |
| Columns | Feature group, Examples, Why it matters |
| Metrics included | 44 total features across 5 groups |
| Values verified | YES — feature list matches `ml/dataset_manifest.json` feature_count=44 |
| Caption | Table 3. Runtime telemetry groups used by the proposed policy. |
| Explanation paragraph | In body text (Telemetry Feature Design section) |
| Main conclusion | Features span network, playback, decision history, QoE trajectory, and system telemetry |
| Limitation | Runtime features (44) differ from training features which include additional future-labeled fields |
| Values verified | YES |
| Manual review needed | NO |

---

## Table 4 — Training-Only Teacher Policies

| Field | Detail |
|---|---|
| Table number | Table 4 |
| Table title | Training-only teacher policies used to create action-quality supervision |
| Paper section | Teacher-Guided / Action-Value Learning |
| Data source | `docs/ml_pipeline.md`, `RESEARCH_PLATFORM.md`, `docs/ablation_study.md` |
| Rows | 5 teacher policies + header |
| Columns | Teacher component, Training role, What it teaches |
| Metrics included | Qualitative: teacher roles |
| Values verified | YES — teacher list matches `RESEARCH_PLATFORM.md` and `ml/generate_teacher_trajectories.py` |
| Caption | Table 4. Training-only teacher policies used to create action-quality supervision. |
| Explanation paragraph | In body text (Teacher-Guided / Action-Value Learning section) |
| Main conclusion | Teacher policies are training-only; they are never reported as benchmark performance |
| Limitation | Teacher policy effectiveness is not individually quantified in the current paper (ablation study required) |
| Values verified | YES |
| Manual review needed | NO |

---

## Table 5 — Dataset, Training and Testing Pipeline

| Field | Detail |
|---|---|
| Table number | Table 5 |
| Table title | Reproducible dataset, training and testing pipeline |
| Paper section | Dataset, Training and Testing Pipeline |
| Data source | `docs/ml_pipeline.md`, `RESEARCH_PIPELINE.md`, `docs/evaluation_protocol.md` |
| Rows | 7 pipeline stages + header |
| Columns | Stage number, Pipeline step, Purpose |
| Metrics included | Qualitative: pipeline stages |
| Values verified | YES — stages match `docs/ml_pipeline.md` sections 1-7 |
| Caption | Table 5. Reproducible dataset, training and testing pipeline. |
| Explanation paragraph | In body text (Dataset, Training and Testing Pipeline section) |
| Main conclusion | Pipeline separates training data from evaluation data; teacher trajectories are training-only |
| Limitation | Pipeline version and exact commands not specified in table (see `docs/ml_pipeline.md` for commands) |
| Values verified | YES |
| Manual review needed | NO |

---

## Table 6 — Deterministic Trace Suite

| Field | Detail |
|---|---|
| Table number | Table 6 |
| Table title | Deterministic trace suite used for the four-seed benchmark |
| Paper section | Trace Design |
| Data source | `docs/trace_design.md`, `backend/experiments/traces/generate_traces.py`, `docs/evaluation_protocol.md` |
| Rows | 10 traces + header |
| Columns | Trace (display name), Difficulty, Real-world interpretation |
| Metrics included | Qualitative: scenario descriptions |
| Values verified | YES — trace names and difficulty levels match `scenario_improvement_report.json` and `cleaned_results_summary.json` |
| Caption | Table 6. Deterministic trace suite used for the four-seed benchmark. |
| Explanation paragraph | In body text (Trace Design section) |
| Main conclusion | 10 scenarios spanning easy, medium, and hard difficulty, each modelling a realistic network challenge |
| Fix applied (June 6) | "Real-world interpretation" column was code names (e.g., "stable wifi easy") — replaced with descriptive natural-language explanations |
| Values verified | YES (after fix) |
| Manual review needed | NO |

---

## Table 7 — Aggregate QoE by Difficulty Group

| Field | Detail |
|---|---|
| Table number | Table 7 |
| Table title | Aggregate QoE by difficulty group |
| Paper section | Results and Discussion |
| Data source | `cleaned_results_summary.json`, `charts/data/01_overall_qoe_by_difficulty_data.json` |
| Rows | 3 difficulty groups + header |
| Columns | Difficulty, Proposed ML QoE, Best practical QoE, Improvement, Interpretation |
| Number of samples | 40 JSON files per algorithm (four-seed means per difficulty group) |
| Scenarios included | All 10 (grouped by difficulty) |
| Algorithms included | ML vs best practical comparator |
| Metrics included | QoE (0-100), percentage improvement |
| Calculation method | Four-seed mean QoE per algorithm per difficulty group |
| Values verified | YES — matches `charts/data/01_overall_qoe_by_difficulty_data.json` |
| Caption | Table 7. Aggregate QoE by difficulty group. |
| Explanation paragraph | Added before Table 7 (June 6 update) |
| Main conclusion | ML outperforms best practical by +10.9% (Easy), +82.8% (Medium), +106.6% (Hard) |
| Actual values | Easy: ML=99.87, best=90.01; Medium: ML=63.56, best=34.77; Hard: ML=61.26, best=29.64 |
| Limitation | Aggregation across scenarios hides per-scenario variation; Table 8 provides finer detail |
| Values verified | YES |
| Manual review needed | NO |

---

## Table 8 — Four-Seed Mean QoE and Improvement by Trace

| Field | Detail |
|---|---|
| Table number | Table 8 |
| Table title | Four-seed mean QoE and improvement by trace |
| Paper section | Results and Discussion |
| Data source | `cleaned_results_summary.json`, `scenario_improvement_report.json`, `charts/data/03_scenario_qoe_comparison_data.json` |
| Rows | 10 scenarios + header |
| Columns | Trace, Difficulty, Best practical QoE, Proposed ML QoE, Gain (%), ML bitrate (kbps), Stall duration (s) |
| Number of samples | 40 JSON files per algorithm (4 seeds × 10 scenarios) |
| Scenarios included | All 10 |
| Algorithms included | ML and best practical comparator per scenario |
| Metrics included | QoE (0-100), improvement (%), mean delivered bitrate (kbps), mean stall duration (s) |
| Calculation method | Four-seed means from 120 validated JSON result files |
| Values verified | YES — matches cleaned_results_summary.json and scenario_improvement_report.json |
| Caption | Table 8. Four-seed mean QoE and improvement by trace. |
| Explanation paragraph | Added before Table 8 (June 6 update) |
| Main conclusion | ML is strongest in all 10 scenarios; largest gains in Video call competition (+287.7%) and Starlink jitter (+251.9%) |
| Key values | Video call: ML=52.25, best=13.48 (+287.7%); Starlink: ML=57.33, best=16.29 (+251.9%) |
| Limitation | Single 120-second sessions; no repeated runs; four seeds provide modest variance coverage only |
| Values verified | YES |
| Manual review needed | NO |

---

## Table 9 — Experimental Data Volume and Sample Coverage (NEW)

| Field | Detail |
|---|---|
| Table number | Table 9 |
| Table title | Experimental data volume and sample coverage |
| Paper section | Experimental Data Volume and Sample Coverage (NEW section added June 6) |
| Data source | `data_consistency_review.md`, `ml/training_metrics.json`, `ml/best_metrics.json`, `ml/dataset_manifest.json` |
| Rows | 21 data items + header |
| Columns | Data item, Value |
| Metrics included | File counts, sample counts, training metrics, chart counts, table counts |
| Values verified | YES (verifiable from project files; training sample count needs npz inspection) |
| Caption | Table 9. Experimental data volume and sample coverage. |
| Explanation paragraph | In new "Experimental Data Volume" section (added June 6) |
| Main conclusion | 120 JSON files, 14,400 timeline records, 44-feature LSTM, 94.66%/95.76% training accuracy |
| Limitation | Exact training/validation split sample counts require loading ml/abr_dataset.npz |
| Values verified | PARTIAL — training sample count needs manual verification |
| Manual review needed | YES — confirm training sample count |

---

## Table 10 — Project Structure and Implementation File Mapping (NEW)

| Field | Detail |
|---|---|
| Table number | Table 10 |
| Table title | Project structure and implementation file mapping |
| Paper section | Project Structure and End-to-End Implementation Pipeline (NEW section added June 6) |
| Data source | Source code inspection, `RESEARCH_PLATFORM.md`, `docs/ml_pipeline.md`, `docs/evaluation_protocol.md` |
| Rows | 21 project layers + header |
| Columns | Project Layer, Purpose, Key Implementation File |
| Metrics included | Qualitative: layer names, purposes, file paths |
| Values verified | PARTIAL — key file paths verified by inspection; some paths require final directory verification |
| Caption | Table 10. Project structure and implementation file mapping. |
| Explanation paragraph | In new "Project Structure" section (added June 6) |
| Main conclusion | Complete 21-layer implementation pipeline from HLS player to chart generation |
| Limitation | File paths may change if directory structure is reorganized before submission |
| Values verified | PARTIAL |
| Manual review needed | YES — verify all file paths against final project directory before submission |
