# Deliverables index (final)

Last updated 2026-07-25. Single place that says where each publication deliverable and its evidence
live. Style rule for all documents: no em dash, no en dash.

## 1. Papers (submittable)

| Paper | Venue class | Language | File | Integrity |
|---|---|---|---|---|
| **Predictive ABR twin, IEEE-style** | Scopus | English | `scopus/final_versions/Makohon_ABR_IEEE-style_FINAL_20260617.docx` | sha256 a54722fb... (2026-07-25 edit) |
| **Predictive ABR twin, Scopus-style** | Scopus | English | `scopus/final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx` | sha256 a61f8541... (2026-07-25 edit) |
| Herald KhNU v2 (earlier 8-seed ABR) | category B | EN + UA abstract | `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx` | submittable |
| **FC-ABR flagship (certificate mechanism)** | Scopus | English | `_work/scopus/deliverables/PaperA_FC-ABR_EN.docx` (+ md `_work/scopus/manuscript/scopus_fcabr_v2.md`) | reviewed |
| **FC-ABR deployment cut** | category B | Ukrainian | `_work/scopus/deliverables/PaperB_Deployment_UA.docx` (+ md `_work/scopus/paperB/paperB_deployment_ua.md`) | reviewed |

The twins were finalized 2026-07-25: novelty sharpened around (1) the generalization-ceiling far-seed
finding, (2) the operating-envelope win-rule, (3) the significant aggregate (p at most 3.3e-7, FDR) plus
rebuffering; "wins 10 of 10" softened to the honest core (positive on all ten at the primary weight,
roughly five to six robust dual-metric wins, disclosed metric-sensitivity 6/10 at mu = 4.3, near-zero
denominator disclosure); zero em/en dashes. Pre-edit backups: `scopus/final_versions/.bak_prenovelty_*`.

## 2. Novelty framing (the twins' advanced contribution)

- **Generalization-ceiling for learned ABR (negative/limits result):** synthetic anticipatory precursors
  are learnable but non-transferable across trace realizations. Seed-disjoint retrains reach training-seed
  policy-rank 0.97 / drop-AUC 1.00 yet convert zero far-seed scenarios; anti-memorization yields one
  transfer only by regressing two robust wins (conservation-of-wins). Memorization, not prediction.
- **Operating-envelope win-rule:** predictive ABR robustly beats reactive ABR on medium, survivable,
  anticipatable-precursor disruptions; ties or loses on abrupt/unforeseeable fades or where conservatism
  is optimal.
- **Significant aggregate (metric-independent):** significantly higher QoE than all three classics
  (paired Wilcoxon, all p at most 3.3e-7, BH-FDR) plus a large rebuffering reduction.

## 3. Charts / figures

- Twin figures: `scopus/final_versions/charts_v2/*.png` (aggregate, gap, frontier, tier, radar, heatmap,
  architecture, flowchart, testbed, efficiency, components, stall, qoe, improvement, bitrate).
- v2 vector figures: `_work/v2/figs/fig_architecture_v2.{png,pdf}`, `fig_flowchart_v2.{png,pdf}`.

## 4. Statistics

- `_work/paper_stats.txt` (comprehensive multi-seed, n=70), `_work/paper_isolated_stats.txt` (isolated
  protocol behind the twins), `_work/v2/stats_8seed.txt` (Herald 8-seed).

## 5. Evidence data (frozen, reproducible)

- `backend/heldout_isolated/` and `backend/heldout_isolated_ext/` (isolated, seed-fixed result JSONs;
  161 files tracked) each with `PROVENANCE.md`. DO NOT re-run evals into these (frozen).
- FC-ABR simulator + browser evidence: `_work/fcabr/analysis/*.json` (metric_robustness, mu16_anchor_delta02,
  p7_control, soft_certificate_sweep, u2_gate, u3_gate, p5/p6), `_work/fcabr/browser/calib2/score_heldout.json`.
- Reconciled headline numbers: `_work/NUMBERS_LEDGER.md`.

## 6. Pinned model / policy artifacts

- `paper_artifacts/` (the twins' isolated model + policy + scorer snapshot), integrity `MANIFEST.sha256`
  (28 entries, all verified OK 2026-07-25). Restoring `paper_artifacts/` is REQUIRED to reproduce the
  twins (tree HEAD differs from the paper artifacts; see `REPRODUCE.md`).
- FC-ABR 2.0 models: `_work/fcabr/analysis/models_u2/`, `models_u3/` (small NN checkpoints).

## 7. Docker image tarball (reproducibility, off-git)

- `_work/isolated_runner_image_20260623.tar` (7.9 GB, readable, correctly gitignored). Pinned image
  `01fa487ab9ba`. USER ACTION REQUIRED: copy this tarball off-machine (the repo has no remote; it is the
  only reproducibility backup of the isolated evaluation environment).

## 8. Provenance / reproduce

- `REPRODUCE.md` (root), plus per-evidence `PROVENANCE.md` under `backend/heldout_isolated*`,
  `_work/scopus/campaign`, `_work/scopus/improve`, `_work/fcabr/browser`.

## 9. Governing plans and state

- `PROJECT_STATE.md` (dashboard), `_work/PUBLICATION_PLAN.md` (two-paper portfolio + winning framing),
  `_work/FC_ABR_2.0_PLAN.md` (mechanism upgrade results), `_work/OPUS_MAX_PLAN.md`, preregistrations
  under `_work/preregistration/`.

## 10. Remaining user-only actions

- Copy the 7.9 GB image tarball off-machine (backup); add a git remote and push (repo is local-only).
- Fill author name, institution, ORCID, DOI placeholders in all docx headers.
- Native-language proofread; venue selection and submission fees.
