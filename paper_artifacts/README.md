# paper_artifacts — frozen artifacts of the publication run (2026-06-23)

The Scopus/IEEE FINAL papers' numbers come from the isolated run documented in
`backend/heldout_isolated/PROVENANCE.md`. This folder pins the EXACT binary
artifacts that produced them, rescued from the isolated Docker image
(`adaptivemlstreaming-isolated-runner:latest`, id 01fa487ab9ba, built
2026-06-23 20:57:44 UTC) on 2026-07-02, because the working tree has since
moved on (newer model + policy).

## Contents (sha256 in MANIFEST.sha256)

- `isolated_image_snapshot/models_v1/` — the deployed model of the run:
  `advanced_lstm.onnx` (model_version **968f1aa80453458e**), plus its
  `model_metadata.json`, `normalization.json`, `feature_schema.json`.
- `isolated_image_snapshot/abr/` — the FULL abr runtime of the run, including
  the exact `advancedPolicy.js` (2398 lines) and `ml.js`/`mlRuntime.js` era files.
- `isolated_image_snapshot/qoe.js` — the QoE module baked into the image.

## To reproduce the paper numbers

1. Restore these artifacts over a checkout: copy `isolated_image_snapshot/abr/*`
   to `frontend/public/abr/` and `isolated_image_snapshot/models_v1/*` to
   `frontend/public/models/v1/`.
2. Use the 4-algorithm roster of the run (ewma_throughput, robust_mpc,
   bola_enhanced, advanced_full), seeds 8/29/47/61, via
   `docker-compose.isolated.yml` (no host mounts; the image must be rebuilt from
   the restored tree) — or simply load the preserved image tarball
   `_work/isolated_runner_image_20260623.tar` (`docker load -i ...`).
3. Score with `python3 scripts/score_linear_qoe.py backend/heldout_isolated`
   (deterministic; must reproduce `scopus/heldout_scores.json`).
4. Statistics: `.venv-ml/bin/python3 _work/scripts/isolated_paper_stats.py`.

Do not confuse these with the CURRENT deployed model in
`frontend/public/models/v1` (a newer research model, 5c1af347...), which is NOT
the paper model.
