# Project Structure Diagrams Report
Generated: 2026-06-06

## Overview

This report documents the project structure diagrams that were planned, their status in the publication document, and any manual review requirements.

NOTE: The current publication document (Makohon_Publishing.docx) describes the system architecture in text form within the "System Architecture" and "Project Structure and End-to-End Implementation Pipeline" sections. No separate architecture diagram PNG files were generated in this pass because:
1. No dedicated diagram generation script exists in the project (diagrams would need a tool like Graphviz, draw.io, or Matplotlib).
2. The task constraint specifies to only use real project files and real generated data.
3. The "System Architecture" section already contains a pipeline text description.

RECOMMENDATION: Generate formal architecture diagrams using the project's existing chart generation Python scripts (scripts/generate_publication_charts.py or similar) and insert them before final submission.

---

## Diagram 1 — Overall System Architecture

| Field | Detail |
|---|---|
| Diagram filename | Not yet generated (requires diagram tool) |
| Figure number | Not yet assigned (would be added before Figure 1) |
| Section | System Architecture |
| Components to show | HLS Player, ABR Controller, Telemetry Collector, QoE Calculator, Stall Detector, ML Inference Engine, Experiment Runner, JSON Logger, Result Validator, Chart Generator |
| Data flow to show | Network trace → HLS player → Telemetry → ABR decision → JSON log → Aggregation → Charts |
| Project files connected | frontend/index.html, frontend/public/abr/policyController.js, backend/experiments/runner.js, backend/experiments/qoe.js, scripts/generate_publication_charts.py |
| Caption recommendation | Figure X. End-to-end architecture of the implemented QoE-aware adaptive streaming evaluation system, showing the connection between HLS playback, ABR decision logic, ONNX ML inference, experiment execution, JSON result logging, and chart generation. |
| Explanation paragraph | Would appear in System Architecture section |
| Manual review needed | YES — Diagram not yet generated; requires Graphviz/draw.io or Matplotlib implementation |

---

## Diagram 2 — HLS Playback and ABR Control Loop

| Field | Detail |
|---|---|
| Diagram filename | Not yet generated |
| Figure number | Not yet assigned |
| Section | System Architecture or ML Policy Design |
| Components to show | HLS.js player, Custom ABR interceptor, Feature extractor, ONNX runtime, Bitrate decision, HLS level setter, Fragment downloader, Buffer monitor |
| Data flow to show | Fragment download → Buffer update → Telemetry sample → Feature window → ONNX inference → Action value score → Bitrate selection → HLS level set → Next fragment |
| Project files connected | frontend/public/abr/advancedPolicy.js, frontend/public/abr/mlRuntime.js, frontend/public/js/core/state.js |
| Caption recommendation | Figure X. ABR control loop showing the per-second decision cycle: telemetry collection, feature extraction, ONNX inference, candidate action scoring, and HLS bitrate selection. |
| Manual review needed | YES — Not yet generated |

---

## Diagram 3 — ML Training Pipeline

| Field | Detail |
|---|---|
| Diagram filename | Not yet generated |
| Figure number | Not yet assigned |
| Section | Dataset, Training and Testing Pipeline |
| Components to show | Benchmark JSON files, Teacher trajectory JSON files, Dataset builder (npz), Normalization schema, LSTM training loop, Checkpoint, ONNX export, Browser deployment |
| Data flow to show | JSON results + Teacher JSON → Dataset builder → NPZ dataset + Normalization → Training → Best model checkpoint → ONNX export → Browser artifacts |
| Project files connected | ml/dataset_builder.py, ml/train_models.py, ml/normalization.json, ml/advanced_lstm.onnx, ml/abr_dataset.npz |
| Caption recommendation | Figure X. Machine learning training pipeline showing the flow from benchmark JSON results and teacher trajectories through dataset construction, LSTM training, ONNX export, and browser model deployment. |
| Manual review needed | YES — Not yet generated |

---

## Diagram 4 — Runtime ML Inference Pipeline

| Field | Detail |
|---|---|
| Diagram filename | Not yet generated |
| Figure number | Not yet assigned |
| Section | ML Policy Design |
| Components to show | Telemetry sample, Feature extraction (44 features), Normalization, Window construction (10x44), ONNX Runtime Web, Action values (4 bitrate candidates), Safety scoring, Bitrate selection |
| Data flow to show | Raw telemetry → 44-feature extraction → Normalization → 10-sample window → ONNX inference → 4 action values → Risk-adjusted scoring → Selected bitrate |
| Project files connected | frontend/public/abr/advancedPolicy.js, frontend/public/abr/mlRuntime.js, ml/normalization.json, ml/advanced_lstm.onnx |
| Caption recommendation | Figure X. Runtime ML inference pipeline in the browser, showing the 44-feature extraction, 10-sample window construction, ONNX inference, and risk-adjusted action value scoring used to select the next HLS rendition level. |
| Manual review needed | YES — Not yet generated |

---

## Diagram 5 — Experiment Execution and JSON Logging Pipeline

| Field | Detail |
|---|---|
| Diagram filename | Not yet generated |
| Figure number | Not yet assigned |
| Section | Experimental Setup |
| Components to show | Trace generator, Puppeteer runner, Headless Chromium, HLS player, ABR controller, Telemetry accumulator, Result JSON writer, Validation checker, Result archive |
| Data flow to show | Network trace → Puppeteer launch → Browser session (120s) → Per-second telemetry → JSON result file → Schema validation → Result archive |
| Project files connected | backend/experiments/runner.js, backend/experiments/server.js, backend/experiments/traces/generate_traces.py, scripts/validate_result_files.js |
| Caption recommendation | Figure X. Experiment execution pipeline showing the flow from deterministic network trace generation through headless browser execution, telemetry collection, JSON result logging, and result validation. |
| Manual review needed | YES — Not yet generated |

---

## Diagram 6 — Data Processing, Aggregation, Chart, and Table Generation Pipeline

| Field | Detail |
|---|---|
| Diagram filename | Not yet generated |
| Figure number | Not yet assigned |
| Section | After Experimental Setup or before Results |
| Components to show | 120 JSON files, Data cleaner, Aggregator, cleaned_results_summary.json, scenario_improvement_report.json, Chart data JSON files (13), Chart PNG generator, Table data, Document update |
| Data flow to show | 120 JSON files → Validation → Cleaning → Aggregation → Chart data → PNG charts → Document insertion |
| Project files connected | scripts/analyze_final_results.js, scripts/generate_publication_charts.py, scripts/build_scopus_publication_full.py, cleaned_results_summary.json, charts/data/, charts/final/ |
| Caption recommendation | Figure X. Data processing and visualization pipeline showing the flow from 120 validated JSON result files through data aggregation, chart data generation, PNG chart rendering, and final document integration. |
| Manual review needed | YES — Not yet generated |

---

## Current State of Architecture Description in Document

The "System Architecture" section contains the following pipeline description (text form):
> "Pipeline: network traces -> dataset generation -> feature windows -> QoE reward calculation -> LSTM training -> model export -> HLS runtime integration -> bitrate decision control -> JSON experiment logging -> JSON validation and cleaning -> result aggregation -> chart and table generation -> publication."

The new "Project Structure and End-to-End Implementation Pipeline" section (added June 6) provides detailed 13-layer descriptions and Table 10 (implementation file mapping).

These text descriptions serve as the architecture explanation in the current document. Formal architecture diagram PNGs would strengthen the paper visually and should be generated before final submission.

---

## Recommendations for Diagram Generation

1. Use Matplotlib (Python) with the project's existing `scripts/generate_publication_charts.py` framework to generate consistent-style architecture diagrams.
2. Or use Graphviz/dot for pipeline flow diagrams.
3. Keep all diagrams in the same visual style as the existing `charts/final/` PNG files.
4. Insert generated diagrams into the document using the same image embedding approach as the existing chart PNGs.
5. Update figure numbering throughout the document after inserting new figures.
