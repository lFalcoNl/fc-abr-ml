# AdaptiveMLStreaming — ML-Based Adaptive Bitrate Control for QoE-Aware 4K Streaming

PhD research project (P. Makohon): a five-head LSTM ABR controller with cross-layer
congestion-precursor input and a calibrated per-rung stall-risk head, deployed as
causal in-browser ONNX inference in a real HLS.js player, evaluated closed-loop
against strong classical baselines (EWMA, BOLA, RobustMPC).

## The paper (canonical)

- **`scopus/final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx`** (+ IEEE-style twin)
- Metric: cited linear QoE (Yin et al., SIGCOMM 2015; Mao et al., SIGCOMM 2017),
  primary rebuffering weight mu = R_max, sensitivity mu = 4.3.
- Headline results (frozen evidence, seeds 8/29/47/61, 10 scenarios x 4 algorithms):
  **10/10 scenario wins** at the primary weight (mean QoE 4.24 vs 2.26/2.99/3.05),
  **-97.6% rebuffering** (2.0 s vs 81.8 s classical mean), **-92.3% stall events**,
  stall-risk head AUC 0.9989, paired Wilcoxon BH-FDR p <= 3.3x10^-7 vs every baseline;
  at the mu = 4.3 sensitivity weight: 6/10 scenario wins, aggregate advantage still
  significant (p <= 0.021) — disclosed in-paper.

## Evidence chain (frozen — do not re-run into these paths)

| artifact | path |
|---|---|
| Raw evidence (160 result JSONs) | `backend/heldout_isolated/` (+ `PROVENANCE.md`) |
| Pinned paper model + runtime (sha256 MANIFEST) | `paper_artifacts/` (model `968f1aa80453458e`) |
| Committed score snapshot | `scopus/heldout_scores.json` |
| Statistics (Wilcoxon/BH-FDR/bootstrap) | `_work/scripts/isolated_paper_stats.py` -> `_work/paper_isolated_stats.txt` |
| Full reproduction guide | `REPRODUCE.md` |

## Repository layout

- `frontend/` — HLS.js player, ABR policies (`frontend/public/abr/`), deployed ONNX model
  (`frontend/public/models/v1/` — NOTE: the working tree carries the NEWER research
  model; the paper model is pinned in `paper_artifacts/`)
- `backend/` — experiment runner, trace generation, HLS media, result stores
- `ml/` — dataset builder, teacher generators (incl. offline-optimal DP), training
- `scripts/` — pipeline entry points, committed deterministic scorer (`score_linear_qoe.py`)
- `docs/` — methodology (evaluation protocol, fairness, ablation, platform)
- `scopus/` — paper directory (`final_versions/` = canonical twins; `_superseded/` = quarantined history)
- `archive/`, `_attic/` — superseded reports and pre-paper generations (kept for provenance; nothing deleted)
- `_work/` — experiment state, evidence snapshots, publication audit

## Reproducing the paper numbers

See `REPRODUCE.md`. Short form: restore `paper_artifacts/isolated_image_snapshot/` over
the tree (or `docker load` the saved image), run `docker-compose.isolated.yml` with the
paper roster, and score with `python3 scripts/score_linear_qoe.py backend/heldout_isolated`
— it must reproduce `scopus/heldout_scores.json` exactly (deterministic).

## Research beyond the paper (dissertation material)

`_work/paper_results_summary.md` and `_work/publication_audit_2026-07-02.md` record the
post-paper research line: the regime-aware 256-unit model, exact-DP feasibility bounds
with browser-replay validation, the anti-memorization generalization study, and the
honest per-metric reconciliation.
