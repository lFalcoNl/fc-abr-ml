# FC-ABR v2.1 Deliverables Index (final)

## Manuscripts (sources of truth)
- Paper A (Scopus EN, mechanism + complete roster): `_work/scopus/manuscript/scopus_fcabr_v2.md`
- Paper B (category B UA, deployment/SLO cut): `_work/scopus/paperB/paperB_deployment_ua.md`

## Rendered deliverables (`_work/scopus/deliverables/`)
- PaperA_FC-ABR_EN.docx (primary, 3 embedded figures) + PaperA_FC-ABR_EN.pdf (supplementary)
- PaperB_Deployment_UA.docx (primary, 1 embedded figure) + PaperB_Deployment_UA.pdf (supplementary)
- PaperA_FC-ABR_EN.md (tracked snapshot of the manuscript)

## Figures (`_work/scopus/figures/`, no AI imagery)
- fig_player_screenshot.png/.eps: REAL running testbed capture (HLS.js + Chromium, live telemetry)
- fig_mu_sweep.png/.eps: dashed/dotted/dash-dot line styles per series, 300 dpi
- fig_roster.png/.eps: hatched bars, log rebuffer axis
- fig_dashboard_telemetry.png: secondary dashboard capture

## Submission kit
- `_work/scopus/IJC_SUBMISSION_CHECKLIST.md`: computingonline.net requirements mapped; READY-TO-PASTE
  84-char title, ~165-word abstract, 9 keywords; user-side items listed.

## Evidence chain (`abr_v2/evidence/phase3_v21/`)
- report_final7_seed123.{txt,json}: the frozen 7-controller held-out verdict
- report_final_seed123.{txt,json}: the prior 6-controller eval (superseded, kept for the record)
- sessions.json: raw per-session data (pure re-scoring reproducibility)
- robustness_mu.{txt,json}, robustness_delta.json, multiseed_heldout.json
- verdict_final_seed123.txt (per-scenario + oracle ceilings), manifests, contract, training histories

## System (`abr_v2/`, branch rebuild/v2)
- Typed tested package (87 unit tests, ruff + mypy --strict, CI), one-command pipeline (`make pipeline`)
- Final model: `artifacts/win_v4_s123/model.pt` (+ abr.onnx parity-gated + contract.json)
- Learned baselines: `pensieve.pt`, `comyco.pt` (fair protocols, convergence-checked)
- Writeups: PHASE3_RESULTS.md, ROBUSTNESS.md, DESIGN_REVIEW.md, ARCHITECTURE.md

## User-only remaining
Git remote push; IJC registration/upload + cover letter; affiliation/ORCID placeholders; final proofread.
