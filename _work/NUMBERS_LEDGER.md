# NUMBERS LEDGER (single source of truth for FC-ABR headline numbers)

Created 2026-07-23 (WP0 / plan item 9). Every headline number in the manuscript
`_work/scopus/manuscript/scopus_fcabr_v2.md` must reconcile to a row here. Drift between
documents is a credibility attack surface; this file resolves the known drifts. No number
is invented: each traces to a frozen file and (where applicable) a re-scoring script whose
anchor checks reproduce the frozen value.

Style: no em dash, no en dash. Ranges written with "to".

Seed discipline: train/fit/calibrate on {7, 42, 123, 999}; held-out sim {8, 29, 47, 61} and
sim head-to-head seed 999; reserved browser {13, 37, 71, 91}. Held-out/reserved seeds are
never fit or calibrated on.

---

## 1. Reconciled ambiguities (the drifts the audit flagged)

### 1.1 Sim FC-ABR QoE: 4.54 vs 4.57 vs 4.571  ->  ONE number: 4.541
- **4.541** = precursor H1 QoE at the scorer's primary weight mu = R_max = 16, seed 999, n = 40.
  Source: `_work/fcabr/analysis/results/mu16_decomp.json` (`qoe_table.precursor.mu_16.0` = 4.540675),
  cross-checked against `_work/fcabr/metric_sensitivity_mu16.txt`. Anchor checks: `all_anchors_match: true`.
- 4.567 = the mu = 15 neighbouring sweep row (NOT mu = R_max). `metric_sensitivity_mu16.txt` mu=15.0.
- 4.571 = `select_results.json` training-seed grid (n = 120) at mu = 4.3, config H = 2: a different
  config, seed set, and weight. Not a headline number.
- RESOLUTION: the single sim headline QoE at the primary weight is **4.541**. Manuscript uses 4.541
  (abstract, Section 5.1, Table 4, Threats). The rounded "4.54" is acceptable shorthand for 4.541.

### 1.2 Material-stall threshold: ONE definition project-wide
- **Material stall = a scenario whose mean rebuffering is at least 1 second.** (The threshold already
  used in Table 3's "scenarios with stall >= 1 s" column.)
- Under it, browser FC-ABR has a material stall in **1 of 10** scenarios (stadium, about 4.0 s);
  dsl (about 0.8 s) and starlink (about 0.8 s) are sub-material.
- The "three residual" items in Section 6.3 are residual mid-play STALLS, not certificate violations.
  The strict certificate-violation rate is 0.000 (Section 1.6 below). Manuscript Section 6.3 and the
  Threats section were rewritten to this single definition and to remove the "residual certificate
  violation" mislabel.

### 1.3 Pareto wording  ->  joint (mean QoE, rebuffering) improvement, never all-axes domination
- At mu = R_max the sim claim is: higher mean QoE (4.541 vs 4.301) AND about one third the
  rebuffering (0.74 to 0.79 s vs 2.26 s). It is NOT a bitrate-axis domination: FC-ABR bitrate
  6.12 Mb/s < Pensieve 6.54 Mb/s. The word "Pareto" was removed/qualified everywhere.

---

## 2. Simulator numbers (seed 999, n = 40, headline config delta=0.3 H=1 max_up=7 unless noted)

| quantity | value | source |
|---|---|---|
| FC-ABR (precursor) QoE @ mu=16 | 4.541 | mu16_decomp.json (4.540675) |
| Pensieve QoE @ mu=16 | 4.301 | mu16_decomp.json (4.300711) |
| certificate alone (throughput-only LCB) QoE @ mu=16 | 3.902 | mu16_decomp.json (3.901625) |
| telemetry gain (thr-only -> precursor) @ mu=16 | +0.639 | mu16_decomp.json |
| FC-ABR QoE @ mu=4.3 (aggressive delta=0.2) | 4.849 | poc2_results.json (headline.precursor) |
| precursor vs thr-only @ mu=4.3 (aggressive) | +0.620 (4.849 vs 4.229) | poc2_results.json |
| precursor vs thr-only @ hard-guarantee H5 | +0.541 (4.110 vs 3.569) | poc2_results.json |
| FC-ABR rebuffer | 0.74 to 0.79 s | poc2_results.json (frontier) |
| Pensieve rebuffer | 2.26 s | poc2_results.json |
| FC-ABR bitrate | 6.12 Mb/s (6.125) | poc2_results.json |
| Pensieve bitrate | 6.54 Mb/s (6.5365) | poc2_results.json |
| FC-ABR bitrate as % of Pensieve (sim) | 94% | derived 6.125/6.5365 |
| mu*_sim (crossover) | 11.1 (exact interp); grid >= 12 | mu_star.json (mu_star_sim_exact 11.102) |
| max sim cliff certificate-violation rate | 0.0172 | poc2_results.json / p1_theorem.md sec.5 |

## 3. Browser numbers (reserved seeds {13,37,71,91}, n = 4/scenario, 40 sessions/controller, mu=16)

Source for all: `_work/fcabr/browser/calib2/score_heldout.json` (Table 3).

| controller | QoE@16 | rebuffer mean s | total rebuffer s | bitrate Mb/s | scenarios stall>=1s |
|---|---|---|---|---|---|
| Pensieve | 5.12 | 11.52 | 115.21 | 6.43 | 9/10 |
| BOLA+tel | 4.21 | 1.15 | 11.52 | 3.94 | 5/10 |
| advanced_full | 4.17 | 0.65 | 6.49 | 3.86 | 2/10 |
| FC-ABR | 3.88 (3.878) | 0.64 | 6.39 | 3.38 | 1/10 |
| RobustMPC+tel | 3.55 | 4.98 | 49.84 | 3.55 | 9/10 |
| EWMA | 2.24 | 2.32 | 23.22 | 2.33 | 6/10 |

- FC-ABR bitrate as % of Pensieve (browser) = **53%** (3.38/6.43).
- 18x total-rebuffer reduction vs Pensieve (6.39 vs 115.21).
- Strict certificate-violation rate = **0.000** on every browser cliff (no certified rung stalled).
  Source: `_work/fcabr/analysis/p1_theorem.md` sec.5, `results/gate_premise.json`.
- rho_rtt (browser RTT-premise miscoverage) = **0.401**. Same source. Downgraded term in Theorem 1.
- mu*_browser = **29.70** (reserved seeds, 10 profiles; mu_star.json) and **30.2** (pooled browser
  cohort incl seed 8; p2_distributional_egress.md sec.5). Manuscript reports "about 30 (29.7 reserved,
  30.2 pooled)".

### 3.1 COHORT NOTE (prevents a false drift reading)
- The **reserved-seed** cohort {13,37,71,91} gives FC-ABR QoE@16 mean = **3.88** (Table 3, headline).
- The **pooled** P2 browser cohort {8,13,37,71,91} (n=41) gives FC-ABR QoE@16 mean = **4.13**.
- These are different cohorts (P2 adds the earlier seed 8), NOT a drift. Tail/egress tables (Table 6,
  tail lens) use the pooled cohort and say so; the headline held-out ranking uses reserved only.

## 4. Cloud-egress economics (P2; browser cohort, delivered-bitrate integral)

Source: `_work/fcabr/analysis/results/p2_tail_egress.json`, `p2_distributional_egress.md` sec.4.

| controller | delivered kbps | GB/hr | QoE/GB @ mu=16 |
|---|---|---|---|
| Pensieve | 6632 | 2.99 | 40.4 |
| advanced_full (browser) | 3988 | 1.79 | 77.3 |
| FC-ABR | 3637 | 1.64 | 66.1 |
| advanced_full (isolated) | 3706 | 1.67 | 81.2 |
| BOLA (isolated) | 4345 | 1.96 | 35.3 |
| EWMA (isolated) | 2382 | 1.07 | 51.5 |
| RobustMPC (isolated) | 4383 | 1.97 | 33.1 |

- FC-ABR delivers 45% fewer bytes than Pensieve at 18x fewer stall seconds; 64% more QoE per GB.
- Field-semantics note: per-tick `lastLoaderDebug.totalBytes` REJECTED (1 Hz undersampling +
  re-request double-counting); egress = delivered-bitrate integral only. p2 sec.1.

## 5. Tail lens (P2 pooled browser cohort, n=41)

| controller | P10 QoE@16 | worst session | worst single stall s |
|---|---|---|---|
| Pensieve | -0.10 | -0.66 | 26.0 |
| advanced_full | 1.65 | 0.59 | 10.1 |
| FC-ABR | 0.60 | -0.70 | 16.2 (stadium) |

## 6. Supporting numbers (unchanged, sourced)

| quantity | value | source |
|---|---|---|
| Pensieve convergence gate | +30.0% (5.182 vs 3.987), 35/40, p=6.6e-7 | pensieve/REPORT.md |
| Safety-layer ablation attribution | -98.5% (35.99 s -> 2328.94 s, about 65x), 17/80 -> 69/80 | ablation_findings.md |
| Ablation mu=4.3 anomaly | un-gated wins 10/10 despite 29 s mean stall, p=1.4e-14 | ablation_findings.md |
| advancedPolicy.js size | 2398 lines | paper_artifacts/isolated_image_snapshot/abr/advancedPolicy.js |
| advancedPolicy.js gate markers | about 30 (numbered through FIX-25 + FIX-B/BRIDGE/P/PACKAGE/REB) | same file (grep) |
| FC-ABR knobs / constants | 2 knobs (delta, H) + 4 named (kappaMin=0.85, bFloorMax=5.0s, rLo=4, rHi=6) | calib2_findings.md |
| DP bound home_evening | 9.651 to 9.655 (+24.9%), replay 8.68 | new_paper_draft.md |
| DP bound fake_recovery | 4.681 to 4.683 (+63.2%), replay -0.38 | new_paper_draft.md |
| JS==Python xcheck | 600 states, max rel err 8.2e-6, 0/4800 set, 0/1800 top-rung | PROVENANCE.md sec.4 |
| precursor_env selftest | 144,000 field checks, max|delta|=0.0 | precursor_env.py::selftest, poc2_precursor_findings.md |
| browser LCB coverage restore | 0.717 -> 0.922 (kappaMin=0.85) | calib2_findings.md |

## 7. Provenance and limitations to keep stated

- P2 cohort split is load-bearing: fcabr + pensieve_trained are browser-only; bola/ewma/robust_mpc
  are isolated-sim-only; advanced_full bridges both (browser 4.31/0.0598/77.3 vs isolated 4.16/0.0556/81.2).
  Cross-cohort reading only through advanced_full.
- All comparative claims via `_work/scripts/stats_report.py` where n supports it; browser n=4/scenario
  supports scenario-level claims only when pooled.
