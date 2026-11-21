# Pre-registration P5: delta/H as an operator SLO dial -- certified service-tier frontier

Date written: 2026-07-23 (BEFORE any P5 result number, frontier row, or gate verdict is computed).
Author: automated execution pass over OPUS_MAX_PLAN section 2, item P5 (sim part only).
Scope of THIS file: the SIM sweep + the 3 locked browser delta values. The browser arm itself is a
later Phase-2 item and is NOT run here.
Honesty rules: OPUS_MAX_PLAN sections 0.3, 0.5 and 5 apply verbatim. Full-table publication regardless
of outcome. Gates never soften after data is seen. NO headline-tier selection after seeing results.

## 0. Mechanism reconciliation (declared before running, honesty note)

The task text names `_work/fcabr/knobsweep.py` as the sweep instrument and says "delta retargets the
trained head WITHOUT retrain". Those two statements are in tension in the current repo:

- `knobsweep.py` drives `certificate.FCABRPolicy`, whose LCB is the trailing empirical delta-quantile of
  throughput history (PoC-1). It has NO trained head; its delta is a raw quantile index and it carries NO
  distribution-free coverage guarantee (docstring: coverage capped ~0.80).
- The phrase "delta retargets the trained head WITHOUT retrain" describes ONLY the PoC-2 precursor
  mechanism: `precursor_certificate.PrecursorFCABRPolicy` + `precursor_lcb.PrecursorLCB`, where delta
  recomputes the one-sided CQR conformal offset `Q = cqr_lower_offset(model, scaler, Xcal, ycal, delta)`
  from the SINGLE trained QuantileMLP head, no gradient step. This is also the published FC-ABR mechanism
  and the one P1's SLO corollary (delta = per-session stall-risk budget) is stated for.

Resolution, locked now: the PRIMARY certified frontier and the service-tier catalog are built on the
PoC-2 precursor CQR trained head (the mechanism the task's "trained head" phrase and P1's corollary
require). The delta-x-H grid design is inherited from `knobsweep.py`/`headline_precursor.py`. As a
transparency cross-check I ALSO run `knobsweep.py` verbatim (PoC-1 empirical-quantile) and publish its
table in full; it is NOT the catalog basis and is not selected from. This choice is fixed here, before any
number is seen, precisely so it cannot be a post-hoc mechanism pick.

## 1. Frozen inputs (read-only; no output path points at any of these)

- `_work/fcabr/models/lcb_precursor.*` (the single trained QuantileMLP head; fit on seeds {7,42}, CQR-
  calibrated on {123}); `_work/fcabr/models/lcb_thr.*` (throughput-only head, for the ablation column).
- `_work/fcabr/precursor_certificate.py`, `precursor_lcb.py`, `precursor_env.py`, `train_precursor_lcb.py`
  (mechanism + calibration collection).
- `_work/fcabr/certificate.py`, `knobsweep.py` (PoC-1 cross-check instrument).
- `_work/scopus/pensieve/{sim.py, actor.pt, gate_final.json, model.py, baselines_sim.py, evaluate.py}`
  (simulator, trained Pensieve reference, harness anchor).
- `scripts/score_linear_qoe.py` semantics mirrored by the in-file `qoe_at_mu` rescore (q - mu*rebuf - |dq|).

## 2. Seed discipline (unchanged from poc2 / P1)

- Fit/calibrate seeds {7,42,123} only feed the LCB head and the CQR offset. Seed 999 is a train seed the
  LCB was NEVER fit or calibrated on; it is the held-out READ, read ONCE for the final frontier table.
- The eight evaluation seeds {8,29,47,61,13,37,71,91} are never loadable in the sim (loader leakage guard);
  {13,37,71,91} are reserved for the Phase-2 browser arm only.
- Env seed 4242, unseen offsets [17,41,73,101], n = 40 episodes/cell (10 profiles x 4 offsets). Byte-identical
  to Pensieve's own final gate.

## 3. EXACT sim grid to sweep (locked)

Primary mechanism: precursor CQR head, delta retargeted per cell via `cqr_lower_offset` (NO retrain).

- delta in {0.01, 0.02, 0.05, 0.10, 0.20, 0.30}   (6 risk levels; spans premium..free)
- H     in {1, 2, 3, 5, 8}                          (5 certificate horizons)
- => 30 cells. Each cell: 40 held-out episodes on seed 999.

FIXED (not swept), declared now so only the (delta,H) dial moves:
- max_up = 7 (smoothness up-cap deliberately relaxed so the frontier reflects the CERTIFICATE alone; the
  guard only ever caps toward a lower, still-certified rung, so it cannot affect soundness).
- window = 8 (LCB history window, the published value).
- CQR calibration label = min effective channel goodput over the next H chunks, recomputed per H from a
  SINGLE calibration rollout collection on seed {123} (the collection is deterministic; the trained MLP is
  never refit -- only the conformal offset Q moves with (delta,H)).

References computed once on the same seed-999 episodes: trained Pensieve, BOLA, RobustMPC.
Ablation column: the throughput-only head (`lcb_thr`) at the same grid, to show the certificate is sound
without the precursor telemetry too (published-vs-ablation, not a selection).

Cross-check (published in full, not catalog basis): `knobsweep.py` verbatim (PoC-1 empirical-quantile,
its own 7 configs on calibration seeds {7,42,123}), plus the same PoC-1 mechanism read once on seed 999.

## 4. The 3 PRE-DECLARED browser delta values (LOCKED NOW for Phase-2)

Reserved browser seeds {13,37,71,91}, certificate horizon H = 5 (the multi-step guarantee horizon),
max_up = 3 (published guarantee smoothness). Only delta changes across the three points:

- PREMIUM  tier: delta = 0.05   (tightest stall-risk budget: <= 5% per-session stall risk over H)
- STANDARD tier: delta = 0.10   (default operating point)
- FREE     tier: delta = 0.30   (loosest budget: trades risk for bitrate/egress)

These three values are frozen by this file and MUST NOT change after the sim frontier is seen. The browser
arm is not run in this session.

## 5. Metrics recorded at every (delta, H) cell

1. Empirical certificate VIOLATION RATE: fraction of mid-play chunks (k>=1) that stalled (rebuf > 1 ms)
   while the policy was playing a certified-safe rung. This is the coverage-validity quantity.
2. Marginal LCB coverage P(realized goodput >= LCB) and horizon-min coverage P(min over next H >= LCB).
3. QoE at mu = R_max = 16 Mb/s (PRIMARY metric; R_max = max ladder rung), recomputed q - 16*rebuf - |dq|.
4. QoE at mu = 4.3 (paper linear reference), recomputed q - 4.3*rebuf - |dq|.
5. Stall seconds (total rebuffer per session, mean over the 40 episodes) + startup/mid split.
6. Delivered GB (egress): sum of ACTUAL delivered chunk bytes (obs["chunk_size"]) over the session,
   mean per session; plus mean encoded bitrate (Mb/s) and QoE@16-per-GB (cloud-economics lens, ties to P2).
7. Switches (smoothness).

## 6. GATE (pre-declared, pass/characterization split)

- COVERAGE-VALIDITY GATE (the only hard gate): empirical violation rate <= delta at EVERY (delta,H) cell on
  held-out seed 999. A cell that violates this is reported as a limit of the exchangeability assumption,
  NEVER silently dropped, and the tier that cell would feed is disqualified with the number shown.
- All (QoE@16, QoE@4.3, stall, egress) outcomes are published for every cell regardless of which tier looks
  good. The catalog is the deliverable, NOT a winner. No headline-tier cherry-pick after seeing results.

## 7. Pre-declared frontier-shape expectation and KILL

Expected monotone shape (declared before running): holding H, increasing delta (looser budget) weakly
increases QoE@16 / bitrate / egress and weakly increases violation rate; holding delta, increasing H
(longer guarantee) weakly decreases bitrate/egress and weakly decreases violation rate (more conservative).

KILL (from the plan): if the pre-registered grid produces a NON-MONOTONE or DEGENERATE frontier (all deltas
collapse to identical behavior), publish that as-is and report the frontier shape honestly; do NOT add grid
points to rescue it. If the sim dial is clean but the concern is the real client, the reported conclusion is
"the sim dial is monotone (and coverage-valid); the browser floor is the Phase-2 question."

## 8. Outputs

- Script: `_work/fcabr/analysis/p5_slo_frontier.py` (+ the verbatim `knobsweep.py` cross-check run).
- Machine results: `_work/fcabr/analysis/results/p5_slo_frontier.json`.
- Deliverable write-up: `_work/fcabr/analysis/p5_slo_frontier.md` (full sim table + tier catalog + locked
  browser deltas + frontier-shape verdict). No frozen dir is written.
