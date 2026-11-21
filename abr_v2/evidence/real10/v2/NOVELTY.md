# Strict novelty check for RC-ABR v2 (2026-10-06)

v1's novelty check (../NOVELTY.md) stands; this file checks only what v2 adds.

## What v2 adds

1. **Per-state risk cells.** The player's causally observed state is partitioned into 5 cells: after a
   stall, low buffer, volatile link, low level, calm. Each cell has its own risk level, so the planner
   can be cautious right after a stall and bolder on a calm link from the first segment of a session.
   In v1, one start level applied everywhere and the online control did not change any decision within
   a session.
2. **Learned allocation of the stall budget.** The cell start levels are chosen on TRAINING windows to
   maximise mean QoE subject to a stall-share budget. The level scale extends above the top forecast
   quantile, so a calm cell can take more risk than any forecast quantile allows.
3. **A certificate along one direction.** The allocation is certified with conformal risk control
   (CRC) on VALIDATION sessions. CRC is applied to a scalar shift of the whole allocation vector
   (z0(lam) = clip(o + lam)), not to the vector itself. The controller is closed loop: the level in one
   cell changes which cells are visited. A one-dimensional family keeps CRC's finite-sample bound on
   the expected session stall share exact with 73 calibration sessions; a multi-dimensional search
   would not.
4. **Per-cell online bounds.** These are deterministic and hold for any loss sequence. Cells partition
   the decisions, so the cell bounds and the global bound hold at once.
5. **An external test** on scenarios the v1 study never used, with all their recordings unseen by every
   learned or calibrated part.

## Method

Web search (2026-10-06):
* conformal risk control with a multi-dimensional parameter, a one-dimensional path, or a closed-loop
  controller;
* Mondrian or group-conditional conformal risk control and risk budget allocation;
* ABR with a state-dependent risk level, a rebuffering budget or a buffer-conditioned conformal step;
* Learn then Test.

Each work below was opened on arXiv to confirm what it does.

## Closest work

| work | id | what it does | relation to v2 |
|---|---|---|---|
| Bridging Conformal Prediction and Scenario Optimization: Discarded Constraints and Modular Risk Allocation, Calafiore | arXiv 2603.19396, 2026 | Combines blockwise calibration certificates into one joint guarantee. A total risk budget is split across coordinates, constraints or horizon steps of finite-horizon control. | **Splitting a risk budget across blocks is NOT new.** There, the engineer picks the split (the paper compares increasing, uniform and decreasing splits). It is not learned to maximise an objective, and the blocks are not closed-loop player states. |
| Conformal Risk Control for Non-Monotonic Losses, Angelopoulos | arXiv 2602.20151, 2026 | CRC with possibly non-monotonic losses and multi-dimensional parameters, with algorithm-dependent (stability) guarantees. Applied to selective classification, segmentation and group fairness. | **Multi-dimensional CRC is NOT new.** v2 deliberately uses a one-dimensional family so that the classical monotone CRC bound applies exactly with few sessions. v2 does not claim a new statistical result. |
| Conformal Risk Training, Yeh, Christianson, Wierman, Yue | NeurIPS 2025, arXiv 2510.08748 | Differentiates through CRC of OCE risks (expected loss, CVaR) during training. Applied to classifier false-negative rate and battery storage. | Learning parameters for efficient risk control is NOT new. v2's learning is a non-differentiable, closed-loop search over cell levels. |
| Learn then Test, Angelopoulos, Bates, Candes, Jordan, Lei | arXiv 2110.01052 | High-probability risk control over a multi-parameter grid by multiple testing | The standard tool for multi-parameter calibration. With 73 sessions and a 3% budget, its p-values have little power. That is why v2 calibrates one direction. |
| D-LACER and BG-CFQS (see ../NOVELTY.md) | arXiv 2605.09508 | Online, group-conditional risk control of throughput FORECAST overestimation | **Group-conditional online control is NOT new for forecasts.** v2 controls a decision outcome, realised stalls. |
| SafeSABR (see ../NOVELTY.md) | arXiv 2605.23560 | Risk-calibrated RL ABR over Starlink | No per-state allocation and no formal stall bound. |

## Verdict

Every ingredient exists on its own. The search found no work that combines the following in an ABR
controller:
* a stall budget allocated across causally observed player states;
* an allocation learned to maximise QoE;
* certification by CRC of the closed-loop controller along the allocation direction;
* deterministic per-state online stall bounds.

The claim is that combination, applied and measured. It is not a new conformal method.

**Must not be claimed:**
* that risk allocation across blocks is new;
* that group-conditional or multi-parameter risk control is new;
* that the CRC bound is a per-session guarantee, since it bounds the expected session stall share
  under exchangeability of validation and test sessions;
* that "first" holds beyond "we found no prior work".
