# Supplementary evidence package

Manuscript: "Machine Learning-Based Adaptive Bitrate Control for QoE-Aware Delivery of Streaming
Services in Cloud Environments" (Makohon P. I.). Every headline number in the paper traces to one of
the frozen evidence files below; nothing in this package was produced after the evaluations were
frozen, and no file was edited after its campaign wrote it.

## Number-to-file map

| Paper location | Claim | Evidence file |
|---|---|---|
| Tables 3a, 3b | complete-roster held-out result (n = 80 per controller), all six paired comparisons | report_final_v22.json |
| Table 3c, Figure 5 | mu-sweep re-scored from identical sessions | robustness_mu.json |
| Table 3d | oracle regret 0.453 and captured-gap shares 60 to 98 percent | oracle_regret_v22.json |
| Figure 6, Section 5.7 | conformal coverage 0.836 at 0.80 target; stall-risk head Brier 0.131 vs 0.044 | calibration_v22.json |
| Section 5.6 | five-seed replication and mean-trajectory significance | five_seed_matrix_summary.json, multiseed_heldout.json |
| Section 5.4 | deployment selected on widened validation (seed 123 over ensemble) | deployment_decision.json, ensemble_selection.json |
| Section 5.4 | pre-registered v2.2 protocol, committed before training | PREREGISTRATION_V22.md |
| Section 4.4 | completed 40-pair realizability map (38 measured Delta values, 2 startup-gate failures disclosed) | delta_map_full40.json |
| raw sessions | per-decision rungs and rebuffering for every session (re-scorable) | sessions_v22.json |
| Figures 2, 3 | drawn programmatically by committed matplotlib scripts (no AI generation) | figure EPS files in this package |
| Figures 1, 7 | unmodified Puppeteer screen captures of the running testbed | fig_player_screenshot.eps, fig_dashboard_telemetry (PNG in paper) |
| Table A | exact software and hardware environment | stated in-paper; per-run manifests in the artifact bundle |

## Reproduction

The evaluation reproduces from one command in the artifact bundle (abr_v2 package: `make pipeline`),
under the seed discipline printed in the paper (training {7, 42, 123, 999} plus derived jitter seeds,
validation {5, 19, 31, 53}, held-out {8, 29, 47, 61, 13, 37, 71, 91}); 87 unit tests, ruff, and
mypy --strict gate the code. The complete artifact bundle (frozen browser image, model checkpoints,
manifests, per-file hashes) is deposited on acceptance per the Data Availability statement.
