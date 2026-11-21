# PROVENANCE — isolated held-out run (the paper's primary evidence)

This folder's 160 JSONs (4 algorithms x 10 scenarios x seeds 8/29/47/61) are the
ONLY source of the numbers in `scopus/final_versions/Makohon_ABR_*_FINAL_20260617.docx`
(Tables 2-3, Figures 4-14, the §6.5 statistics). Scored by the committed
`scripts/score_linear_qoe.py`; committed score snapshot: `scopus/heldout_scores.json`
(written 2026-06-23 22:30 UTC, minutes after the run; re-verified byte-identical
2026-07-02). Statistics: `_work/scripts/isolated_paper_stats.py`
-> `_work/paper_isolated_stats.txt`.

## Exact run timeline (reconstructed + verified 2026-07-02 audit)

| Time (UTC, 2026-06-23) | Event |
|---|---|
| 13:45-19:40 | Classics pass (ewma_throughput, robust_mpc, bola_enhanced; 120 runs) |
| 20:50:36 | Model **968f1aa80453458e** trained + deployed to `frontend/public/models/v1` (predecessor 69009447 archived) |
| 20:57:44 | Isolated Docker image rebuilt (`adaptivemlstreaming-isolated-runner:latest`, id 01fa487ab9ba, 7.94 GB) |
| 21:00-22:29 | advanced_full pass (40 runs) inside that image |
| 22:30 | `scopus/heldout_scores.json` committed score written |

## The exact artifacts that produced these results

Preserved (extracted from image 01fa487ab9ba on 2026-07-02) in `paper_artifacts/isolated_image_snapshot/`:

- **Model** `models_v1/advanced_lstm.onnx` — model_version `968f1aa80453458e`,
  sha256 `968f1aa80453458eec7bfad4f3aff65e76346663ab268ae91f94970f71eae797`,
  trained 2026-06-23T20:50:36Z, stall_risk_auc 0.99889 (the paper prints 0.9989).
- **Policy** `abr/advancedPolicy.js` — 2398 lines,
  sha256 `e35300af31b16b69fcc303b01e693277263e7162d6985e165e01caf18e370d6c`
  (pre-dates the Jun-24+ regime-aware additions in the working tree).
- Full local safety tarball of the image: `_work/isolated_runner_image_20260623.tar` (not committed).

NOTE: the current working tree has moved on (models/v1 now holds a NEWER model,
advancedPolicy.js is ~3000 lines). Reproducing the paper requires the artifacts
above, NOT the tree HEAD — see `REPRODUCE.md`.

## Caveats recorded by the 2026-07-02 audit

- These JSONs carry no model_version/policy-hash fields (schema v4 of the era);
  provenance above was reconstructed forensically (timestamps + image extraction)
  and is definitive. Future runners stamp model_version into metadata.
- The classics pass ran on the same-tag image built earlier the same day; classics
  do not load the model, so this does not affect any number.
- Do NOT re-run evaluations into this directory — it is frozen paper evidence.
