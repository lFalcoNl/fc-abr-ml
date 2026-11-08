# Independent idea panel: ML win plan (coordinator workflow wf_20d1b609-756, 36 agents)

# Optimisation plan for W3: making the ML win the browser test on rebuffer and VMAF together

I read only the sources and reports. I did not run anything and wrote nothing to the repo. Every effect size below is projected from the D2 and precheck numbers, not measured.

## Corrections to the ideas before building

One rule in the ideas is wrong. sim15/SOURCE.md R2/R3 (origin/claude/r14-w3) says that when the executed rung at the covering index cov = floor((pos+3)/2) is below q, and buffer ≥ 3 s, and dash.js is not in ABANDON_LOAD, dash.js re-fetches **every** segment from cov to the buffer end. This is just the normal sequential pointer, with no check of each segment's rung.

- **C1's R(r)={j: E[j]<r} is wrong.** At decision time h=0 the number of re-fetched segments is n_rep = nmax − cov + 1.
- **"Free return" holds exactly when E[cov] ≥ q.** This means only the covering segment's rung matters. The B3 critic's guess that dash.js skips segments already at that rung is not supported by the source.

## Ranked ideas

1. **A1′/C1′, burst-exact planner (the core).**
   - At h=0, use the exact burst: n_rep, its size in bytes, one RTT per request, and 0.36 s of dead time on every quality change, with no buffer gain while replacing.
   - Credit the VMAF of replaced segments that finish before playback reaches them.
   - Bookkeep only the ML's own executed rungs, E[], including its abandon refetches. Mirror ABANDON_LOAD with the decider's own clock or by counting segments.
   - This replaces the W3 cost-scale knob; do not stack the two.
   - It targets 1.11 of the ML's 1.40 s/session of stalls.
2. **B1/D1/A2 hard backstop, folded into #1 rather than built as a separate filter.**
   - Block an up-switch if the post-burst buffer at quantile τ_cal is below F + 0.15 s.
   - τ_cal is an empirically calibrated capacity quantile (today P10 is exceeded 16.8% of the time in slow windows), cross-fitted by recording.
   - No ThroughputRule clone and no import of dashjs14 code. If a cap is wanted, use the ML's own forecaster: bitrate ≤ s·Q_α.
3. **B2′, part (i): charge the burst at every DP stage** (approximate, assumes a homogeneous buffer), plus a continuous buffer reference B_ref with a terminal value.
   - B_ref is derived from the forecaster.
   - No regime gate, and no thresholds copied from the test's slow definition.
   - It targets the ML's low buffer at burst time (5.2 s vs 7.1–7.9 s for dash.js) and the 0.142 per-burst stall rate even at or below the ThroughputRule rung.
4. **B3′, VMAF stabilisers:**
   - a downside-only buffer floor whose feasibility check includes n_rep;
   - step caps of +2 up and −3 down;
   - a dwell of 4 segments after a down-switch;
   - a high-buffer "free upgrade" in normal windows (B ≥ B_hi and C_p50 > 1.5× the top rung).
   - Separately, a planner-cap fix: cap = target_s(last), i.e. 30 s at the top rung.
5. **C2′, adaptive conformal inference (ACI) on τ.** Two-sided, τ ∈ [0.03, 0.20], updated only on back-to-back downloads. Cheap; worth about −0.03 to −0.08 s/session.
6. **Earlier abandon trigger.** The ML abandons at a median buffer of 1.3 s vs 5.4–6.0 s for dash.js. Worth about 0.05 s/session; a single lever.
7. **E1 learned burst model:** use only as an offline calibration diagnostic.
8. **E2 DAgger:** defer. It is costly, and the reserve-pool leakage the critique found must be fixed first.

## Candidate families for sim15 (screen in parallel; each sits on F1's best cell)

**F1 (core, #1+#2):**
- credit {0, 1} × F {1.0, 2.0} s × τ_cal {≈P10-eff, ≈P05-eff} × switch_weight {0.75, 1.5} = 16 cells.
- W3 cost-scale = 0, guard = none, qc = 0.36 s.

**F2 (stall floor, #3+#5+#6):**
- V {0, 1} × κ {2, 6} × ACI {off, on}, with the abandon lever as a single on/off arm. That is 8 cells plus 1 arm.

**F3 (VMAF, #4):**
- 4 single levers: floor+caps, dwell, free-upgrade (B_hi {14, 20}), cap = target_s.
- Then 1 combination arm.

## Order of work

- **Day 0:**
  - Write the LEDGER entry: grids, gates, selection rule, split hashes.
  - Write `fs_replay` (a pure function) and parity-test it against sim15 `last_dl` on burned rows. It must agree on at least 97% of rows.
  - Calibrate τ on d2_replay_ml, cross-fitted by recording.
  - Check whether dash.js's VMAF edge comes from normal or slow windows; this decides how much weight F3 gets.
- **Days 1–2:** run F1 next to the best cell of the current W3 18-variant grid.
- **Days 2–3:** run F2 and F3 on top of F1's best.
- **Day 4:** combine, run on the confirm split, freeze, and take one browser look.

## Choosing the winner without overfitting

- **Data:** burned rp9/rp13 windows plus train6 positions 0–7999 and 10000–29999. Split by recording into SEL (2/3) and CONF (1/3). Never touch reserve_fresh, devweek, holdout, confirm or stageB lists.
- **Selection on SEL:**
  - Among cells that pass every gate, take the one with the best minimum one-sided z across the 12 primaries.
  - Compute it against browser-calibrated comparator levels: ThroughputRule from the 4.7.4 port with +qc, and BOLA at browser level, because sim15 under-reads BOLA's slow-window stalls by about 45%.
  - Prefer a cell on a plateau: its grid neighbours should also pass.
- **CONF:** confirm only the single chosen cell. If it fails, stop and do not re-pick.
- **Then:**
  - freeze with candidate14 under a new build_path r15 (a new hash);
  - make one logged browser look on reserve_fresh (150 slow + 150 normal), after which it counts as burned;
  - report non-primary ablations (sw15 vs ml15, and fastSwitch off);
  - disclose in the method that the planner is player-aware.

## sim15 gates (with replacement on, abandon_block on, qc 0.36)

| Gate | Target |
|---|---|
| Slow rebuffer | ML ≤ 0.5 × ThroughputRule(+qc) |
| Per-burst P(stall) | ≤ 0.06 |
| Replacement stalls | ≤ 0.10 s/session |
| Normal-window VMAF | ≥ sw15 − 0.05 |
| Slow-window VMAF | ≥ sw15 − 0.3 for F1/F2; ≥ sw15 + 0.8 for F3 |
| Slow up-switches | ≤ 3.0 per session |
| Slow delivered bitrate vs Fugu | no worse than sw15 |
| Decide latency | p99 of decide_s within budget |
| n_rep prediction | ≥ 97% agreement |
| Power | power14 projects 12/12 at ≥ 80% power |

## Browser success criteria per primary test

These come from the precheck CI widths scaled to n = 300 under Holm. With ML stall variance reduced, the targets need roughly:

- **Rebuffer superiority vs ThroughputRule (0.0053):** ML ≤ about 0.0028, i.e. about 0.30 s/session.
- **Rebuffer non-inferiority vs BOLA:** ML ≤ about 0.0035 (upper CI of ML − BOLA below 0.001).
- **Rebuffer vs RobustMPC and Fugu:** expected easy.
- **VMAF:**
  - vs Fugu: currently −0.74 pooled and −2.41 in slow windows. Needs ≥ +0.5 with CI > 0. This is the binding test and the one I am least sure of.
  - vs ThroughputRule: currently −0.08. Needs ≥ +0.5.
  - vs BOLA (currently +0.78) and RobustMPC (currently +1.6): keep the margin.
- **Yin QoE vs all 4:** keep the margins, including +59 vs ThroughputRule.
- **Secondary cells:** no comparator significantly better anywhere. Watch slow-window delivered bitrate vs Fugu (−124 kb/s pooled today), vmaf_p5 and worst_switch_step.

Projections: F1 brings stalls to about 0.45–0.6 s/session; F1+F2 to about 0.3–0.45. A 12/12 result depends on F3 closing the VMAF gap to Fugu, and I would put that at 50% or less.

## Message to W3 (under 350 words)

> W3: plan for r15, ML-only.
> 1) Fix the replacement model per SOURCE R2/R3: when E[cov] < q and B ≥ 3 and not ABANDON_LOAD, ALL segments cov..buffer-end are re-fetched (n_rep = nmax − cov + 1). E[cov] ≥ q means the switch is free. Write `fs_replay` from the ML's own executed rungs and abandon refetches. Parity vs sim15 last_dl must be ≥ 97% before anything else.
> 2) F1 = RCABR15, an exact h=0 burst in _plan and _chance_ok:
>    - bytes at cumulative-capacity quantiles, no TTP for the burst part;
>    - 0.36 s on every quality change; no buffer gain while replacing;
>    - VMAF credit for replaced segments that land in time;
>    - hard post-burst floor F + 0.15 s at τ_cal, cross-fitted by recording on d2_replay;
>    - ABANDON_LOAD mirror for 10 s.
>    Set cost-scale = 0 and guard = none (no stacking). Grid: credit{0,1} × F{1,2} × τ{P10eff, P05eff} × sw{0.75, 1.5}.
> 3) On F1's best, run two families:
>    - F2: all-stage burst charge plus forecaster-derived B_ref (V{0,1} × κ{2,6}), two-sided ACI on back-to-back requests, an earlier-abandon arm.
>    - F3: downside-only floor including n_rep, step caps +2/−3, a 4-segment dwell, high-buffer free upgrade (B_hi{14,20}), cap = target_s as a separate lever.
>    No TR clone, no dashjs14 import, no copied slow thresholds.
> 4) Hygiene: LEDGER first. SEL/CONF = 2/3 and 1/3 of burned rp9/rp13 + train6 (0–7999, 10000+), split by recording. Select on SEL (all gates, then max min-z vs browser-calibrated levels, plateau preferred). Confirm one cell on CONF; no re-pick. Freeze r15 (new hash), then ONE reserve_fresh 150+150 browser look. Non-primary ablations: sw15 vs ml15, fastSwitch off.
> 5) sim gates:
>    - slow rebuffer ≤ 0.5× Thr(+qc); per-burst P(stall) ≤ 0.06; replacement stalls ≤ 0.10 s/session;
>    - normal VMAF ≥ sw15 − 0.05; slow VMAF ≥ sw15 − 0.3 (F3: +0.8);
>    - slow up-switches ≤ 3; Fugu bitrate no worse; decide p99 within budget; power14 12/12 ≥ 80%.
> 6) Browser targets: rebuffer ≤ ~0.0028 (beats Thr) and ≤ 0.0035 (non-inferior to BOLA); VMAF ≥ +0.5 vs Fugu and Thr; Yin margins kept; recompute D2 T3/T4.
> First, today: check whether dash.js's VMAF lead is in normal or slow windows. VMAF vs Fugu is the binding test.

## Top ideas (critique score)
- A1 Replacement-exact planner: charge the fastSwitch burst inside RCABR9._plan / _chance_ok, add the 0.36 s quality-change dead time, and make down-then-up costly (6.5)
- C1 Burst-exact chance constraint on up-switches (BCC): P(stall during the dash.js fastSwitch burst) <= eps, with VMAF credit for replaced segments that finish in time (6.0)
- B2 Replacement-aware Lyapunov DP: charge the fastSwitch burst and the 0.36 s dead time at EVERY planned up-switch, and add a regime-adaptive drift-plus-penalty buffer term (BOLA-style virtual queue) with a terminal buffer value (5.8)
- D1 Replacement-aware up-switch gate: ThroughputRule envelope + predicted post-burst buffer floor (one direct jump, no step limit) (5.5)
- B1 Burst-safe up-switch admissibility: exact fastSwitch-burst chance constraint plus a BOLA-O cap on up-switches (down and hold stay free) (5.2)
- E1 Browser-calibrated up-switch burst-risk model, used as a price and cap in the RCABR9 DP (5.2)