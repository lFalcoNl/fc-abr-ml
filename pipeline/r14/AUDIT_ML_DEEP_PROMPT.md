# Deep end-to-end audit of the R14 ML ABR (owner task, scheduled 22:00 UTC+2, 2026-11-04)

## Goal
Find, with evidence, WHY the ML ABR loses to the competing algorithms under fair evaluation, fix the real root causes, and produce the strongest genuinely better ML agent. Success = statistically meaningful improvement on the registered family (12 one-sided superiority tests, Holm, recording-clustered paired bootstrap of pipeline/r14/w4/analysis14.py, pooled 50/50 slow/normal), never a benchmark trick. Decided only in the real browser in the end.

## The system under audit (read these first)
- Repo lFalcoNl/fc-abr-ml. Branches: main (DECISIONS.md, LEDGER, pipeline/r14/w4 analysis/power/prereg, pipeline/r14/metrics scorer, REVIEW_PANEL_R14.md, PANEL_ML_WIN_PLAN.md, W3_BRIEF_SUPERIORITY.md); claude/r14-w3 (pipeline/r14/w3: ladder14, sim14, sim15 = sim14 + dash.js fastSwitch replacement, cand15 candidates/screens, oracle15, browser14 D1/D2 reports, retrain, sel/sel_v2 results); claude/r14-w1 (realdash14: unmodified dash.js 4.7.4 harness, arms.js bridge, decider14, onscreen.py scorer, Puffer shim, results/pilot, precheck, segtable).
- ML lineage: r11c family = learned transmission-time predictor (TTP), throughput forecaster (quantiles), stall nets, learned abandonment trigger (abandon9c/Learned11), MPC-like planner with VMAF term; r15 wrapper (replacement-aware cost, F1 exact burst, F3 VMAF levers, chunk0 rule now removed); srch = receding-horizon search with sim15 model over calibrated forecast quantile paths (+ recalibrated quantiles rq, terminal value tv); L5 imitation of a clairvoyant oracle (failed).
- Comparators (unmodified, generic defaults): dash.js 4.7.4 ThroughputRule, BOLA (native); Puffer RobustMPC, Fugu (released code 7694567 + model bbr-20220115-1, via once-per-segment bridge, 0 parity mismatches). Player: dash.js 4.7.4 defaults (buffer 12 s / 30 s at top, fastSwitch on), Chrome for Testing 141, mahimahi replay of Puffer traces, media Tears of Steel 8 rungs 145..5902 kb/s, 2-s segments, 100-s sessions (K=50).
- Fair rules now in force: every arm starts at dash.js's default rung (2); primary VMAF / Yin bitrate scored by the time-weighted copy-on-screen rule; Yin q = nominal ladder rate.

## What is already known (do not rediscover; verify or refute)
- Browser pre-check (sw15): ML lost rebuffer to both dash.js arms; D1/D2: per-request download physics matches sim within ~4%; the excess stall comes from buffer drained by fastSwitch replacement bursts followed by a stall (sim15 with replacement reproduces per-arm browser stall rates within CIs).
- Oracle B (clairvoyant search, old rules) showed ~3 VMAF of headroom in the DECISION RULE, not the forecast; oracle A (current planner + true capacity) did not reach it.
- Lever families L1 (search), L2 (forecast recalibration: P10 exceedance 17% -> 10%), L3 (replacement upgrades), L4 (earlier abandon), L5 (imitation) results: cand15/results/sel*/; best under fair rules (sel_v2 RESCORE.md): srch_l40+rq+tv2 9/12, VMAF vs Fugu about -1.5 pooled (z -15), BOLA rebuffer z +1.9..+2.9, RobustMPC VMAF +0.8..+1.6, Fugu Yin +2.4..+2.8. Fair rules moved Fugu +0.99 and RobustMPC +1.46 VMAF (start rung).
- Latest: the oracle-B rerun under fair rules and the ablation table (LEDGER 50ef336b) — read their result first; if the fair-rule oracle shows full superiority is infeasible, the audit must say so plainly and focus on the best achievable honest claim.

## Audit layers (one independent auditor each; every finding needs file:line or data evidence, effect size, and a testable fix)
1. Model architecture: TTP, forecaster, stall nets, trigger: capacity, inputs, calibration, failure modes on slow links.
2. Training pipeline + dataset quality: train6 provenance and coverage of slow regimes, label leakage, train/SEL/browser distribution shift, class imbalance (stalls are rare), seed variance.
3. Feature engineering + state representation: what the planner sees vs what it needs (buffered-segment rungs at playhead+3 s, replacement state, abandonment state, startup), normalisation, staleness.
4. Objective / reward: planner utility vs the registered metrics (Yin with nominal q, on-screen VMAF, rebuffer ratio), weights, horizon, terminal value; is the ML optimising the right thing?
5. Inference + decision logic: planner/search correctness, horizon, quantile choice, tie-breaking, latency, numerical issues, edge cases (start, end, outages, after abandon).
6. Adaptation + QoE strategy: switching behaviour, up/down dynamics, buffer management vs BOLA's buffer target, how Fugu reaches higher slow-window VMAF, whether the ML is too conservative or too aggressive by regime.
7. Player integration: arms.js bridge, fastSwitch interaction, abandonment path, timing of decisions, decider14 parity with sim, any asymmetry between ML and comparators.
8. Decision-diff auditor: per-decision comparison of ML vs each competitor on the same windows/states (sim15 SEL and burned browser rows): where, when (buffer level, throughput regime, session phase) and why the ML chooses worse; quantify the loss decomposition.
9. Exploit/validity auditor: is any ML gain due to the evaluation setup (scoring rule, sim artefacts, calibration of comparator levels, trace selection) rather than better decisions? Is the ML genuinely learning?
Two skeptics verify each major finding; refuted findings are dropped.

## Implementation rules (W3 implements; Sonnet subagents for code, Haiku runners for compute)
- LEDGER hypothesis line with hashes on main before every run, list or freeze.
- Data: SEL for selection, CONF once only for a candidate that clears z >= 4 on all 12 (calibrated); never open the 2024-05 dev week, holdout, stage B, confirm or reserve_fresh before the freeze; never re-analyse RP13. Training only on train6/burned data, cross-fitted by recording.
- Fairness: comparators and player unmodified and identical; no ML-only player setting; disclose any player-awareness.
- Every lever bit-identical to the current candidate when off (test_equiv15.py); multi-seed evaluation (all 5 ML seeds) with clustered bootstrap CIs; report effect sizes, not just pass/fail.
- No benchmark-specific hacks (no per-trace or per-competitor tuning; no thresholds copied from the slow-window definition).
- Honesty: report failures and infeasibility with numbers; never invent results; claim nothing without statistically meaningful evidence.
- Engineering: detached resumable jobs with a background wait armed; disk >= 3 GB; no pkill -f / force-push / git reset --hard.

## Deliverables
1. pipeline/r14/AUDIT_ML_DEEP.md on main: ranked root causes (evidence, effect size, confidence), the decision-diff decomposition, the exploit/validity verdict.
2. Implementation plan with experiments (multi-seed, SEL-only, CIs) sent to W3 (session_01DiwyE4e6dnFJUcwPwZBN52); W3's per-round SEL tables (raw + calibrated, min z, all 12 z's).
3. DECISIONS entry for every claim-relevant decision.
4. Owner report (UTC+2): root causes, what changed, measured effects with CIs, honest status and next step.
