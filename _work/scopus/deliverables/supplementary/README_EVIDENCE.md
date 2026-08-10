# Supplementary evidence package

Manuscript: "Machine Learning-Based Adaptive Bitrate Control for QoE-Aware Delivery of Streaming
Services in Cloud Environments" (Makohon P. I.). Every headline number in the paper traces to one of
the frozen evidence files below; nothing in this package was produced after the evaluations were
frozen, and no file was edited after its campaign wrote it.

Locations below use the numbering of the **v4 submission manuscript**
(Makohon_ABR_Scopus-style_v4_20260808.docx). The extended full-history version (v3, 20260801) carries
the same numbers under its own section numbering and is available as a technical-report companion.

## Number-to-file map

| Paper location (v4) | Claim | Evidence file |
|---|---|---|
| Tables 2, 3 | complete-roster held-out result (n = 80 per controller), all six paired comparisons | report_final_v22.json |
| Table 4, Figure 5 | mu-sweep re-scored from identical sessions | robustness_mu.json |
| Table 5, Section 6.1 | oracle regret 0.453 and captured-gap shares 60 to 98 percent | oracle_regret_v22.json |
| Section 6.2 | per-episode oracle values bounding the residual (oracle-thin) cells | oracle_sessions_v22.json |
| Figure 6, Section 6.3 | conformal coverage 0.836 at 0.80 target; stall-risk head Brier 0.131 vs 0.044 climatology | calibration_v22.json |
| Section 5.3 | five-seed replication and mean-trajectory significance | five_seed_matrix_summary.json, multiseed_heldout.json |
| Section 4.5 | deployment selected on widened validation (seed 123 over ensemble) | deployment_decision.json, ensemble_selection.json |
| Section 4.5 | pre-registered protocol, committed before training | PREREGISTRATION_V22.md |
| Table 6, Section 7.1 | completed 40-pair realizability map (38 measured Delta values, 2 startup-gate failures disclosed) | delta_map_full40.json |
| raw sessions | per-decision rungs and rebuffering for every session (re-scorable at any mu) | sessions_v22.json |
| Figures 1, 2, 4, 5, 6 | drawn programmatically by a committed matplotlib generator (no AI generation), 600 dpi plus vector | EPS masters in this package |
| Figures 3, 7 | unmodified Puppeteer screen captures of the running testbed | fig_player_screenshot.eps (dashboard capture is PNG in the paper) |
| Table 1 | exact software and hardware environment | stated in-paper; per-run manifests in the artifact bundle |

## Reproduction

The evaluation reproduces from one command in the artifact bundle (abr_v2 package: `make pipeline`),
under the seed discipline printed in the paper (training {7, 42, 123, 999} plus derived jitter seeds,
validation {5, 19, 31, 53}, held-out {8, 29, 47, 61, 13, 37, 71, 91}); 87 unit tests, ruff, and
mypy --strict gate the code. The complete artifact bundle (frozen browser image, model checkpoints,
manifests, per-file hashes) is deposited on acceptance per the Data Availability statement.
