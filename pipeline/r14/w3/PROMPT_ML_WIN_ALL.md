# Brief: make the ML ABR significantly better than every comparator on every primary metric

## Role and goal
You are the lead engineer for the FC-ABR ML adaptive-bitrate controller (repo `lFalcoNl/fc-abr-ml`; working branch `claude/r14-w3`; pipeline on `main`). Make the ML **significantly better than each of the four comparators on all three primary metrics**:
- Yin QoE (bitrate);
- rebuffer ratio;
- mean VMAF.

Every one of the 12 tests must be **superiority** (no non-inferiority margins), one-sided, Holm-corrected over all 12, with the recording-clustered paired bootstrap of `pipeline/r14/w4/analysis14.py` on the pooled 50/50 slow/normal sample. In addition, no comparator may be significantly better on any secondary metric, regime or tail; startup is judged in the browser.

The comparators are:
- dash.js 4.7.4 ThroughputRule;
- dash.js 4.7.4 BOLA;
- Puffer RobustMPC (released code);
- Puffer Fugu (released code).

They run unmodified in Chrome with `fastSwitchEnabled=true` (the dash.js default).

Success is decided only in the **real browser** (W1's harness), never in the simulator.

## Where things stand (read before acting)
- `pipeline/r14/w3/browser14/D1_REPORT.md` and `D2_REPORT.md` explain the browser loss. dash.js fastSwitch re-downloads buffered segments after an up-switch, and this caused 93% of the ML's excess stalls. Per-request download physics matches the simulator to within 4%.
- **sim15** (`pipeline/r14/w3/sim15/`, `SOURCE.md`, `results/VALIDATION.md`) models fastSwitch and reproduces browser stall rates. Comparator levels must be browser-calibrated (`cand15/score_screen.py --calibrated`).
- `pipeline/r14/w3/cand15/results/sel/FRONTIER.md` holds 42 variants on the SEL set (1,200 windows). The ML already beats ThroughputRule and RobustMPC on all three metrics and every comparator on Yin QoE. Two cells fail, and they fail together:
  - **VMAF vs Fugu.** Best is −0.56, CI [−0.70, −0.42]. Fugu reaches slow-window VMAF 88.8 by rebuffering 8.3%.
  - **Rebuffer vs BOLA.** BOLA's slow-window rebuffer is 1.13%, at VMAF 74.7.
- Every variant so far lies on one VMAF-vs-stall trade-off curve. Winning all 12 requires moving that curve outward, not along it.

## Plan, in this order; stop and report at each gate
1. **Feasibility bound first.** In sim15, on SEL only, run a clairvoyant planner that knows the future capacity, with the same fastSwitch rules and ladder. Report the oracle's frontier: slow-window VMAF against rebuffer.
   - If no oracle point has VMAF > Fugu and rebuffer < BOLA, with margin, on slow windows while keeping the normal-window lead, **stop**. Report that full superiority is infeasible on these traces, with the numbers. Do not tune further.
2. **Quantify the gap** between the oracle and the best current cell, and attribute it to three sources:
   - forecast error, measured with the planner's calibrated quantiles (P10 is beaten 17% of the time on slow links);
   - utility (bitrate vs per-segment VMAF);
   - replacement handling.
3. **Close the largest source**, one lever family at a time. Candidates:
   - **Better slow-link capacity forecasting.** Retrain or recalibrate on the train6 positions only, cross-fitted by recording.
   - **Deliberate replacement upgrades.** Use dash.js's re-download to raise quality of already-buffered segments when the burst fits with margin; Fugu wastes 19% of its bytes on blind re-downloads.
   - **Per-segment VMAF utility with lookahead.** Rung 0 → 1 is worth +29 VMAF; top rungs are worth about 2.
   - **Earlier, calibrated abandonment.**
4. **Select** on SEL by the best minimum one-sided z across the 12 superiority tests, plateau preferred. Confirm the single pick once on CONF; if it fails, stop and do not re-pick. Freeze with a new build path and hashes. Hand the fresh reserve (150 slow + 150 normal) to W1 for the browser check.

## Rules (non-negotiable)
- **LEDGER first.** Write a hypothesis line with hashes in `pipeline/LEDGER.jsonl` on `main` before every run, list or freeze.
- **Data:**
  - Development data only: SEL for selection, CONF once.
  - Never open the 2024-05 dev week, holdout, stage B or confirm lists, or any `reserve_fresh` recording before the freeze.
  - Never re-analyse RP13's result.
- **Fairness:**
  - Comparators stay unmodified.
  - No player-setting change that applies to the ML only.
  - Disclose any player-awareness the ML uses.
- **Honesty:**
  - Report failures and infeasibility plainly, with numbers.
  - Never invent results.
  - Never weaken a test or margin to manufacture a win. A change to the claim is the coordinator's decision, and it must be logged before any confirmatory look.
- **Engineering:**
  - Keep every new lever bit-identical to the current candidate when off (`test_equiv15.py`).
  - Make long jobs detached and resumable, and keep a background wait armed so the container is not reclaimed.
  - Keep disk ≥ 3 GB free.
  - Never use `pkill -f`, force-push or `git reset --hard`.
  - Use Sonnet for coding and Haiku runners for compute.
- **Communication:** send the coordinator a one-line report per round; for the oracle gate, send the frontier table.

## Deliverables
1. The oracle frontier and the feasibility verdict.
2. A gap attribution table.
3. Per-round SEL tables (raw and calibrated) with min-z.
4. The CONF result.
5. The frozen candidate's hashes.
6. A hand-off note to W1.
7. A final report stating plainly which of the 12 cells the browser check won, lost or left inconclusive.
