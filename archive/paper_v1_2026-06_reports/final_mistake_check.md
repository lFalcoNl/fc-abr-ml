# Final Mistake Check Report
Generated: 2026-06-06

This report documents all issues found in Makohon_Publishing.docx and whether each was fixed, left as-is, or requires manual review.

---

## Issues Found and Fixed

### Fix 1 — Abstract: Developer directory paths exposed

| Field | Detail |
|---|---|
| Location | Abstract, paragraph 1 |
| Problem | "scopus_legit_files/advanced_best_by_seed_v5" and "scopus_json" are internal directory names not appropriate for a published paper |
| Fix Applied | Replaced with: "The cleaned publication dataset comprises 120 validated JSON experiment records, with 40 files per reported algorithm covering 10 deterministic network scenarios across four random seeds (7, 42, 123, and 999). Each 120-second experiment produces one JSON result file containing per-second telemetry, yielding 14,400 individual timeline records in total." |
| Verification Source | `data_consistency_review.md`, `bitrate_distribution_report.json`, `Makohon_Publishing.md` |
| Manual Review Needed | NO |

---

### Fix 2 — Experimental Setup: Developer directory paths exposed

| Field | Detail |
|---|---|
| Location | Section "Experimental Setup", paragraphs 1 and 2 |
| Problem | Internal directory names "scopus_legit_files/advanced_best_by_seed_v5" and "scopus_json" appeared in paper body text |
| Fix Applied | Replaced with professional wording: "validated best-seed archive" and "stable reference result archive" |
| Verification Source | `result_provenance.json`, `Makohon_Publishing.md` |
| Manual Review Needed | NO |

---

### Fix 3 — QoE Version Mismatch

| Field | Detail |
|---|---|
| Location | Section "Evaluation Metrics / QoE Formula" |
| Problem | Paper stated "qoe_0_100_v5" but the actual production code in `backend/experiments/qoe.js` uses "qoe_0_100_v7_balanced_opportunity" and the CODEX handoff says to keep v7 |
| Fix Applied | Updated to reference "qoe_0_100_v7_balanced_opportunity" and added NEEDS MANUAL REVIEW note |
| Verification Source | `backend/experiments/qoe.js` (line 3: `QOE_OBJECTIVE_VERSION = "qoe_0_100_v7_balanced_opportunity"`), `ml/dataset_manifest.json` |
| Manual Review Needed | YES — Verify the version string matches exactly what is in the final submitted JSON result files before submission |

---

### Fix 4 — Trace Table: Code names in "Real-world interpretation" column

| Field | Detail |
|---|---|
| Location | Table 6, "Real-world interpretation" column |
| Problem | The column contained internal code names (e.g., "stable wifi easy", "home evening mild congestion") instead of academic descriptions |
| Fix Applied | Replaced all 10 code names with descriptive natural-language explanations based on `docs/trace_design.md` |
| Verification Source | `docs/trace_design.md`, `backend/experiments/traces/generate_traces.py` |
| Manual Review Needed | NO |

---

### Fix 5 — Capitalization: "Qoe Advantage" → "QoE Advantage"

| Field | Detail |
|---|---|
| Location | Section "Decision-Timeframe Analysis", description paragraph |
| Problem | "Qoe Advantage:" should be "QoE Advantage:" |
| Fix Applied | Corrected capitalization |
| Verification Source | Consistent usage throughout the rest of the document |
| Manual Review Needed | NO |

---

### Fix 6 — Figure Captions: All 13 captions were too brief

| Field | Detail |
|---|---|
| Location | Figures 1-13 captions |
| Problem | All figure captions were single-sentence descriptions without quantitative information, metric names, units, sample counts, or aggregation method |
| Fix Applied | All 13 captions replaced with detailed academic captions including: metric name, scale, seed count, sample count, aggregation method, and interpretation hint |
| Verification Source | Chart data files in `charts/data/`, `cleaned_results_summary.json`, `decision_timeframe_selection.md` |
| Manual Review Needed | NO |

---

### Fix 7 — Figure 13: Image missing from document

| Field | Detail |
|---|---|
| Location | Figure 13 position in document |
| Problem | Figure 13 caption exists but no chart image (PNG) is embedded in the document. Pictures 1-13 in the XML cover Figures 1-12; Figure 13 has no drawing element |
| Fix Applied | Added NEEDS MANUAL REVIEW note to Figure 13 caption specifying the exact file to insert: `charts/final/10_decision_4_competing_video_call_999_panel.png` |
| Verification Source | Inspection of document XML — only 13 drawing elements found for 13 figure captions, but Figure 13 has no drawing after its caption |
| Manual Review Needed | YES — Insert `charts/final/10_decision_4_competing_video_call_999_panel.png` as Figure 13 before submission |

---

## Issues Found - Analysis Paragraphs Missing (Fixed by Adding)

### Fix 8 — Missing Figure Analysis Paragraphs

| Field | Detail |
|---|---|
| Location | After Figures 1-13 |
| Problem | No detailed analysis paragraphs existed after any figure. Academic papers require explanation of what each chart shows, what the data means, and what the limitations are |
| Fix Applied | Added 3-paragraph professional academic analysis after every figure (Figures 1-9 after the image, Figures 10-13 after the caption/image) |
| Verification Source | Chart data files in `charts/data/`, `cleaned_results_summary.json`, `scenario_improvement_report.json`, decision window data files |
| Manual Review Needed | NO |

---

### Fix 9 — Missing Table Introduction Paragraphs

| Field | Detail |
|---|---|
| Location | Before Tables 7 and 8 |
| Problem | Tables 7 and 8 had no introductory explanation of what they show, how values were computed, or what conclusion can be drawn |
| Fix Applied | Added introduction paragraphs before Tables 7 and 8 explaining data source, metric calculation, and interpretation guidance |
| Verification Source | `cleaned_results_summary.json`, `scenario_improvement_report.json` |
| Manual Review Needed | NO |

---

## Issues Found - Missing Sections (Fixed by Adding)

### Fix 10 — Missing Section: Experimental Data Volume and Sample Coverage

| Field | Detail |
|---|---|
| Location | New section added before Discussion |
| Problem | Paper did not explain data volume (file counts, sample counts, seed counts, training metrics) |
| Fix Applied | Added section with Table 9 documenting all data volume figures verified from project files |
| Verification Source | `data_consistency_review.md`, `ml/training_metrics.json`, `ml/best_metrics.json`, `ml/dataset_manifest.json`, `bitrate_distribution_report.json` |
| Manual Review Needed | YES — Verify total file count and seed list against final result archive before submission |

---

### Fix 11 — Missing Section: Project Structure and End-to-End Implementation Pipeline

| Field | Detail |
|---|---|
| Location | New section added before Discussion |
| Problem | Paper described the system only briefly in "System Architecture" without explaining each implementation layer, its inputs/outputs, and its role in the pipeline |
| Fix Applied | Added comprehensive section describing 13 implementation layers with layer-by-layer explanations and Table 10 mapping layers to implementation files |
| Verification Source | `RESEARCH_PLATFORM.md`, `RESEARCH_PIPELINE.md`, `docs/ml_pipeline.md`, `docs/evaluation_protocol.md`, source file inspection |
| Manual Review Needed | YES — Verify all file paths in Table 10 against final project directory before submission |

---

## Items Still Requiring Manual Review

| # | Location | Issue | Action Required |
|---|---|---|---|
| 1 | Title page | Author name placeholder "[INSERT YOUR FULL NAME HERE]" | Insert real author name |
| 2 | Title page | Institution, Department, City, Country placeholder | Insert real affiliation |
| 3 | Title page | ORCID "to be inserted" | Insert real ORCID |
| 4 | Title page | e-mail "to be inserted" | Insert real e-mail |
| 5 | Top of document | DOI "https://doi.org/to-be-assigned" | Insert real DOI after acceptance |
| 6 | QoE formula section | QoE version "qoe_0_100_v7_balanced_opportunity" — verify this matches final JSON files | Confirm against submitted result files |
| 7 | Figure 13 | Chart image missing (no PNG embedded for 4th decision window) | Insert `charts/final/10_decision_4_competing_video_call_999_panel.png` |
| 8 | References | Only 7 references listed — check target journal minimum and verify all are correctly formatted | Review against journal submission requirements |
| 9 | Data volume table | "Single run per seed; no repeated run statistics" — if repeated runs become available, update | Update if repeated runs added |
| 10 | Project structure table | File paths in Table 10 — verify all paths are correct before submission | Spot-check key paths |
| 11 | System Architecture section | "Pipeline: network traces -> dataset generation -> ..." uses informal arrow notation | Consider replacing with a formal diagram reference |

---

## Items Verified as Correct (No Fix Needed)

| # | Item | Verification Source |
|---|---|---|
| 1 | Algorithm names (Proposed QoE Aware ML ABR, EWMA Throughput ABR, Hybrid Buffer Throughput ABR) | `algorithm_naming_audit.md` |
| 2 | QoE formula structure (additive components) | `formulas.md`, `backend/experiments/qoe.js` |
| 3 | Bitrate ladder values (707, 1390, 3937, 7435 kbps) | `ml/dataset_manifest.json` |
| 4 | Number of JSON files (120 total, 40 per algorithm) | `data_consistency_review.md`, `bitrate_distribution_report.json` |
| 5 | Number of scenarios (10) | `scenario_improvement_report.json` |
| 6 | Number of seeds (4: 7, 42, 123, 999) | `ml/model_metadata.json`, `Makohon_Publishing.md` |
| 7 | QoE values in Tables 7 and 8 | `cleaned_results_summary.json`, `advisor_review_evidence_matrix.json` |
| 8 | Decision window time ranges and metrics | `decision_timeframe_selection.md`, `decision_timeframe_selection.json` |
| 9 | ML model parameters (44 features, 10-sample window) | `ml/dataset_manifest.json`, `ml/normalization.json` |
| 10 | Training metrics (val loss 22.45→1.51, accuracy 94.66%/95.76%) | `ml/training_metrics.json`, `ml/best_metrics.json` |
| 11 | Stall validation approach | `stall_validation_report.md` |
| 12 | Stall duration values in chart data | `charts/data/05_stall_duration_by_trace_data.json` |
| 13 | Buffer stability values | `charts/data/07_buffer_stability_by_trace_data.json` |
| 14 | Switch count values | `charts/data/08_switching_by_trace_data.json` |
