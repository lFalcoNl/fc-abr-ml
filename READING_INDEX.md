# Reading index

Where everything lives, in the order a reader should open it. Paths are repo-relative unless marked
EXTERNAL. Current branch `rebuild/v2`; the publishing snapshot is tagged `v3-publishing-final-20260808`.

## 1. Start here (the deliverables)

| File | What it is |
|---|---|
| `scopus/final_versions/Makohon_ABR_Scopus-style_v4_20260808.docx` | **THE SUBMISSION MANUSCRIPT** (IJC / computingonline.net) |
| `scopus/final_versions/Makohon_ABR_IEEE-style_v4_20260808.docx` | Same content, IEEE conventions |
| `_work/scopus/deliverables/PaperA_v4_FC-ABR_EN.pdf` | Reading copy of the submission manuscript |
| `_work/scopus/deliverables/PaperB_Deployment_UA.pdf` | Ukrainian category-B paper (deployment cut) |
| `_work/scopus/deliverables/supplementary_fcabr.zip` | Reviewer evidence package (see 4) |
| `_work/scopus/IJC_COVER_LETTER.md` | Cover letter draft (two PENDING fields) |
| `_work/scopus/IJC_SUBMISSION_CHECKLIST.md` | Journal rules vs status; paste-ready title/abstract/keywords |

## 2. Manuscript sources (edit these, not the .docx)

| File | Notes |
|---|---|
| `_work/scopus/manuscript_v4/scopus_fcabr_v4.md` | v4 source, 12.2k words, single-generation, novelty-led |
| `_work/scopus/manuscript/scopus_fcabr_v2.md` | v3 source, 24k words, full audit trail (technical-report companion) |
| `_work/scopus/paperB/paperB_deployment_ua.md` | Paper B source (Ukrainian) |
| `_work/v4/build_twins_v4.py` | Builds the v4 twins (TNR, OMML equations, 15-check verifier) |
| `_work/v3/build_twins_v3.py` | Same for the v3 line |
| `scripts/md_to_docx.py`, `scripts/md_to_pdf_html.py` | Deliverable renderers |

## 3. Supervisor compliance

| File | Notes |
|---|---|
| `_work/supervisor_directives_response_2026-08-01.md` | The 5 latest directives, item by item, incl. figure-provenance table and the 600 dpi addendum |
| `_work/supervisor_comments_response_2026-07-11.md` | The 21 inline comments with dispositions |

## 4. Evidence (every number in the paper traces here)

| File | Backs |
|---|---|
| `abr_v2/evidence/phase3_v21/report_final_v22.json` | Tables 2 and 3: roster result, all six paired comparisons |
| `abr_v2/evidence/phase3_v21/sessions_v22.json` | Raw per-session rungs and rebuffering (re-scorable at any mu) |
| `abr_v2/artifacts/v22_s123/robustness_mu.json` | Table 4 and Figure 5: the mu sweep |
| `abr_v2/evidence/phase3_v21/oracle_regret_v22.json` | Table 5: oracle regret and captured gap |
| `abr_v2/evidence/phase3_v21/calibration_v22.json` | Figure 6 and Section 6.3: coverage 0.836, risk-head Brier |
| `abr_v2/evidence/phase3_v21/five_seed_matrix_summary.json`, `multiseed_heldout.json` | Section 5.3: seed robustness |
| `abr_v2/evidence/phase3_v21/deployment_decision.json`, `ensemble_selection.json` | Section 4.5: validation-only deployment choice |
| `abr_v2/PREREGISTRATION_V22.md` | The protocol committed before training |
| `_work/feasibility/realizability_map/delta_map_full40.json` | Table 6: the completed 40-pair realizability map |
| `_work/feasibility/realizability_map/browser_replay_results/` | The 38 raw browser replay sessions |
| `abr_v2/PHASE3_RESULTS.md`, `abr_v2/ROBUSTNESS.md` | Narrative write-ups of the result and the 7-axis battery |

## 5. The system (code)

| File | What it does |
|---|---|
| `abr_v2/src/abr/policy/safety.py` | The certificate: buffer-reachability recursion, phase-aware |
| `abr_v2/src/abr/policy/neural.py` | The deployed policy: conformal LCB, in-set argmax, veto, cap |
| `abr_v2/src/abr/features/schema.py` | The 32-feature causal contract (single source of truth) |
| `abr_v2/src/abr/features/codegen_js.py` | Generates the browser feature builder from that schema |
| `abr_v2/src/abr/training/` | Teacher, dataset, training loop, validation selection |
| `abr_v2/src/abr/policy/pensieve.py`, `training/comyco_il.py` | The two learned baselines |
| `abr_v2/src/abr/eval/oracle.py` | The clairvoyant reference behind the regret analysis |
| `abr_v2/src/abr/export/contract.py`, `export/onnx_export.py` | Parity-gated export + the serve contract |
| `abr_v2/src/abr/cli.py` | One pipeline: build-data, train, export, eval, robustness |

## 6. Browser port of v2.2 (in progress)

| File | Status |
|---|---|
| `frontend/public/abr/fcabrV22Policy.js` | The runtime (faithful port of neural.py + safety.py) |
| `frontend/public/abr/featuresGenerated.js` | GENERATED from schema.py; do not hand-edit |
| `frontend/public/models/fcabr_v22.onnx`, `fcabr_v22_contract.json` | Exported model + serve contract |
| `_work/fcabr/browser_v22/xcheck_v22.py` | Byte-fidelity cross-check (Python vs JS) |
| `_work/fcabr/browser_v22/xcheck_v22_report.json` | **PASS**: exact zeros on all four families |
| `abr_v2/tests/unit/test_codegen_js.py` | Proves the generated JS equals the Python features under node |

Remaining: player-interface adapter (telemetry to RawTick), then the held-out browser campaign.

## 7. Figures

| File | Notes |
|---|---|
| `_work/scopus/figures/generators/gen_paper_figs.py` | Draws all five programmatic figures; self-checks vs evidence |
| `_work/scopus/figures/*.png` | 600 dpi rasters (765 to 1267 effective ppi at embed width) |
| `_work/scopus/figures/*.eps` | Vector masters for journal production |
| `fig_player_screenshot.png`, `fig_dashboard_telemetry.png` | Unmodified Puppeteer captures of the running testbed |

## 8. Reproduction and backup

| File | Notes |
|---|---|
| `abr_v2/README.md`, `abr_v2/ARCHITECTURE.md`, `abr_v2/DESIGN_REVIEW.md` | How the package is built and why |
| `abr_v2/Makefile` | `make pipeline` reproduces the evaluation; `make test` runs the 89 tests |
| `scripts/score_linear_qoe.py` | The committed scorer (every QoE number comes from here) |
| EXTERNAL `~/Desktop/PHD/FCABR_BACKUP_STAGING_20260802/` | git bundle + model tars + SHA256SUMS + restore README |
| EXTERNAL `_work/isolated_runner_image_20260623.tar` | Frozen browser image (7.5 GB, copy off-machine separately) |

## Still yours to do

Fill the two `[[PENDING]]` fields (affiliation, ORCID) in the twins and cover letter; create the GitHub
remote and push; copy the backup staging folder plus the image tar off-machine; sign into Google in
Chrome if you want the supervisor doc re-checked for newer comments; register and upload at IJC.
