# PREREG8 plan: audit, dev-only development to full dominance, then a 5-seed confirmation and sealed test

Written 2026-10-20 before any PREREG8 window was read. It executes `CLOUD_AUDIT_WIN_PROMPT.md` (parts A, B, C).

## Weeks (chosen by file size only, every day non-empty; no study has read them)

| split | days | windows | use |
|---|---|---|---|
| train6 | 2022-01-01..14 | positions 0..7999, 10000..29999 | training (all learned models) |
| trainsel | 2022-01-01..14 | positions 8000..9999 | development selection |
| dev6 | 2022-02-15..21 | first 1500 | Part B development (already read in PREREG6 development) |
| devcheck | 2022-07-01..07 | first 1500 | Part B: a candidate must also improve here |
| confirm8 | 2023-10-01..07 | first 1500 | Part C: one look, sealed (gate8.py only) |
| test8 | 2024-01-01..07 | first 3000 | Part C: one run, sealed (gate8.py only), after a confirm8 pass |

Spent and never reused: 2022-03, 2022-04, 2022-06, 2022-09, 2022-11, 2023-01, 2023-03, 2023-08. Reserved for a real-player
RP2: 2023-09.

## Part B target (dev data only)

For the ML's 5-seed mean and for each of its 5 seeds alone, against every comparator (each comparator with 5 seeds is
paired seed for seed and by its 5-seed mean):
- superior on linear QoE and on the five stall metrics (rebuffer time, rebuffer ratio, stall count, stalled share,
  longest stall);
- non-inferior on startup (margin max(10%, 0.25 s)) and bitrate (2% of the comparator's mean);
- one-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05, on the 1500 dev6 windows; a candidate
  counts only if it also improves on devcheck (`ml8.py target`).

Comparators (audit-corrected, retrained under rule A1, 5 seeds each where learned, tuned on dev6 with an equal
budget): TTP-MPC (Fugu approximation, PREREG4 data size), TTP-MPC6 (the same with the ML's 28000 training
windows), MPC, RobustMPC, BOLA, Pensieve-Puffer.

## Rules

- Never read confirm8 or test8 before Part C, never rerun a sealed look, never change a claim after a result.
- Every iteration is logged in LEDGER.jsonl with its dev numbers and kept or reverted, and committed.
- Part B stops at the target or after 20 iterations without a new best; then Part C does not run.

## Amendment 1 (2026-10-21, before any ML-vs-final-comparator result): comparator strength

Tuning showed TTP-MPC with its A1-retrained predictor (fugu recipe, seed 0) at a lower best dev QoE (12.207, h8 mu32)
than the audit-fixed planner with PREREG4's predictor (12.288 at h5 mu16, a different TRAIN set). To make sure the
retraining does not weaken a comparator, the TTP predictors are also trained without rule A1 in the rollouts (recipes
fugu_noa1 and parity_noa1, otherwise identical, 5 sets each) and tuned on the same grid; TTP-MPC and TTP-MPC6 each
use the variant (A1 or no-A1 labels) and setting with the higher pooled dev6 QoE. This can only make the Part B
target harder for the ML.

## Amendment 2 (2026-10-21, before any ML-vs-final-comparator result): PREREG4 checkpoints compete

The A1-retrained Pensieve-Puffer seeds (11.10-11.42 dev6 QoE) are also weaker than PREREG4's checkpoint (11.825 with
the same harness). So PREREG4's own checkpoints compete as further variants: TTP-MPC's PREREG4 predictor
(p4_models/ttp4_s0.npz) on the same tuning grid, and PREREG4's Pensieve-Puffer (p4_models/pensieve_puffer_s42.pt).
Each comparator is the variant with the highest pooled dev6 QoE (a 5-seed variant by its 5-seed mean); a winning
PREREG4 checkpoint is a single-seed comparator, against which every ML seed is tested. Again this can only make the
target harder.
For the same reason TTP-MPC6's variants include PREREG6's own TTP-MPC6 predictor (p6_models/ttp6_s0.npz, the parity
data without rule A1), tuned on the same grid (added 2026-10-21, still before any ML-vs-final-comparator result).
