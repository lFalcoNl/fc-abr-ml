# Owner brief (2026-11-04 ~14:45Z): ML significantly better than every comparator on every primary metric

## Goal
Make the ML ABR (r14 candidate line, branch claude/r14-w3) significantly better than each of the 4 comparators on all 3 primary metrics (Yin QoE bitrate, rebuffer ratio, mean VMAF): 12 tests, ALL superiority (no non-inferiority margins), one-sided, Holm over the 12, recording-clustered paired bootstrap of pipeline/r14/w4/analysis14.py on the pooled 50/50 slow/normal sample. In addition no comparator may be significantly better on any secondary, regime or tail (Holm-corrected family); startup judged in the browser.
Comparators: dash.js 4.7.4 ThroughputRule, dash.js 4.7.4 BOLA, Puffer RobustMPC, Puffer Fugu, unmodified, Chrome, fastSwitchEnabled=true (dash.js default). Success is decided only in the real browser (W1 harness), never in the simulator.

## Where things stand
- D1/D2 (pipeline/r14/w3/browser14): fastSwitch re-downloads caused 93% of the ML's excess browser stalls; per-request physics matches the sim within 4%.
- sim15 models fastSwitch and reproduces browser stall rates; comparator levels must be browser-calibrated (cand15/score_screen.py --calibrated).
- cand15/results/sel/FRONTIER.md: 42 variants on SEL (1200 windows). ML beats ThroughputRule and RobustMPC on all 3 metrics and everyone on Yin QoE. Two cells fail together: VMAF vs Fugu (best -0.56 [-0.70, -0.42]; Fugu slow VMAF 88.8 at 8.3% rebuffer) and rebuffer vs BOLA (BOLA slow rebuffer 1.13% at VMAF 74.7). All variants lie on one VMAF-vs-stall curve; winning all 12 requires moving the curve outward.

## Plan (stop and report at each gate)
1. Feasibility bound: in sim15 on SEL only, a clairvoyant planner (knows future capacity; same fastSwitch rules and ladder). Report its frontier (slow-window VMAF vs rebuffer). If no oracle point has VMAF > Fugu AND rebuffer < BOLA with margin on slow windows while keeping the normal-window lead: STOP, report infeasibility with numbers, no further tuning.
2. Gap attribution between oracle and best current cell: forecast error (calibrated quantiles; P10 beaten 17% on slow links), utility (bitrate vs per-segment VMAF), replacement handling.
3. Close the largest source, one lever family at a time: slow-link capacity forecasting (retrain/recalibrate on train6 positions only, cross-fitted by recording); deliberate replacement upgrades (use dash.js re-download to upgrade buffered segments when the burst fits with margin); per-segment VMAF utility with lookahead (rung 0->1 = +29 VMAF, top rungs ~2); earlier calibrated abandonment.
4. Select on SEL by best minimum one-sided z across the 12 superiority tests (plateau preferred). Confirm the single pick once on CONF; if it fails, stop, no re-pick. Freeze (new build path + hashes). Hand the fresh reserve (150 slow + 150 normal) to W1 for the browser check.

## Rules
- LEDGER first (hypothesis line with hashes on main before every run, list, freeze).
- Data: SEL for selection, CONF once. Never open the 2024-05 dev week, holdout, stage B, confirm lists or any reserve_fresh recording before the freeze. Never re-analyse RP13.
- Fairness: comparators unmodified; no ML-only player setting; disclose any player-awareness of the ML.
- Honesty: report failures/infeasibility plainly with numbers; never invent results; never weaken a test or margin to manufacture a win (claim changes are the coordinator's, logged before any confirmatory look).
- Engineering: every new lever bit-identical to the current candidate when off (test_equiv15.py); detached resumable jobs with a background wait armed; disk >= 3 GB; no pkill -f, force-push or git reset --hard; Sonnet for code, Haiku runners for compute.
- Communication: one line per round to the coordinator; frontier table for the oracle gate.

## Deliverables
Oracle frontier + feasibility verdict; gap attribution table; per-round SEL tables (raw + calibrated) with min-z; CONF result; frozen hashes; W1 hand-off note; final report stating which of the 12 cells the browser check won, lost or left inconclusive.
