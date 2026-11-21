# Pre-registration: metric-robustness of the browser result (stall-awareness sensitivity)
Date 2026-07-23. Declared BEFORE running. Motivated by the objection "linear QoE is not stall aware."

## Question
Is FC-ABR's browser ranking an artifact of the linear QoE metric's fixed stall weight? How stall-aware
must the metric be before FC-ABR overtakes each baseline?

## Data (fixed, no new runs)
The decisive held-out browser campaign: `_work/fcabr/browser/calib2/score_heldout/` per-session logs,
6 controllers x 10 scenarios x reserved seeds {13,37,71,91}. No new seeds, no new evaluation, no tuning.

## Metrics (all CITED, all reported, none cherry-picked)
1. Linear QoE (Mao/Yin), q(Mb/s) - mu*rebuf/N - |dq|, swept over the WHOLE range
   mu in {4.3, 8, 12, 16, 20, 25, 30, 40}. The committed scorer's `linear_qoe` is reused verbatim, so
   mu=4.3 and mu=16 reproduce the published numbers exactly. Reporting the whole curve, not one mu.
2. Rebuffering ratio (Dobrian SIGCOMM 2011; Krishnan-Sitaraman IMC 2012): total_rebuffer /
   (total_rebuffer + play_time). Parameter-free, stall-only. Lower is better.
3. Stall-event frequency: total_stall_events / duration_min. Parameter-free.
4. Log-utility QoE (Yin 2015, their log variant): q_log(R) = log(R/R_min), swept over the same mu grid
   for its rebuffer weight. Reported as a secondary lens; the log utility gives bitrate diminishing
   returns, a standard alternative.

## What is NOT allowed (integrity)
- No custom/invented metric. No nonlinear stall model with hand-picked weights presented as a standard.
- A faithful ITU-T P.1203 needs the TU-Berlin reference implementation (not installed). If used at all
  it requires an authorized `pip install itu-p1203` and is reported as its own clearly-labeled lens,
  never a hand-rolled approximation called "P.1203".
- Every controller and every scenario is reported. FC-ABR's losses (easy no-stall links) are shown.

## Pre-committed reading
- If FC-ABR overtakes the field only above some mu* (stall weight), report mu* honestly and anchor the
  realistic operating point to the cited stall-impact literature, rather than declaring victory at a
  chosen mu.
- If FC-ABR loses under every metric, report that (the metric is not the issue).
- The metric-free stall dominance (rebuffer ratio, stall frequency) is reported regardless.

## Gate
This is a sensitivity/robustness analysis reported ALONGSIDE the primary linear QoE, not a replacement.
The paper's headline metric stays the cited linear QoE (supervisor mandate). This characterizes its
sensitivity; it does not re-pick the headline.
