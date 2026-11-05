# ML release audit R9–R14 and R15 design

**Scope and access.** I could not repoint the remote: the permission classifier refused `git remote set-url`. Everything here comes from local refs: main 2f127287/5aad4356, w3 63866de1, w6 986e3951, x1 fedb8648 and x2 10333675. The W3 gate commit fa558a87 is not on disk, so the R14 gate numbers come from `pipeline/r14/R14_RESULT.md`. I opened no protected data and cite RP13 only from its committed summary.

## 1) Release-by-release summary

| Release | Architecture | Results | Main weakness |
|---|---|---|---|
| **R9** (r9i, final9) | Quantile forecaster g8c (15 taus, horizons 1–48 s) mixed 0.75 with a transmission-time predictor (TTP). RC-ABR 10 dynamic program over 12 segments of 4.004 s, chance constraint at tau 0.1, a stall classifier, and a per-seed stall price from 7.9 to 129.4. A learned abandonment trigger (abandon9c) always refetches rung 0. | PREREG9 simulator: 288/288 on confirm9 and on test9 (FINAL_REPORT_2026:53-61). Under physics v5 it falls to 251/288 on confirm8. | In the R9 ablation, comparators given the trigger close most of the stall gap (LEDGER:337). Abandonment was free under physics v4. The stall price was tuned to hit a QoE target. |
| **R10** (r10b) | r9i plus physics v5, the stall10 classifier and a drain-aware rule (abandon10). Stall_cap and max_dl_ratio are turned off. | RP9 browser: **FAIL 47/48**. QoE vs TTP-MPC +0.013, p 0.107; the simulator gave +0.049 on the same windows (TEST_LOOKS:31). | 86% of the 583 real abandonments were false alarms, and all 583 refetched rung 0 (LEDGER:370). |
| **R11** (r11c) | r10b with each trigger threshold ×1.5, chosen on observe-only real data. | RP10: **PASS 48/48**, QoE +0.068 (LEDGER:379). | Fewer stalls caught in time (42/57 vs 57/59). The stall margin vs RobustMPC is thin (p 0.034–0.092). |
| **R12** (r12a/b, branch only) | Graded refetch (abandon12). | No candidate. r12b scored −0.051 QoE vs r11c in the real pilot (r12 LEDGER:382-384). | Rule-based refetch: the simulator ranked it ahead and the real pilot reversed that. |
| **R13** (r11c on a new pool with Fugu and BBA) | Unchanged r11c. | confirm13 and test13 360/360 in the simulator. RP13 browser: **FAIL 58/60**: P.1203 vs BBA p 0.209, stalls vs RobustMPC p 0.074 (LEDGER:394-404). | The stall p-value drifted with every look. The successors (ssimobj, maxup, r13a) all died (LEDGER:386-392). |
| **R14** (sw15 → srch_abm_rqbins1_never_j2_k76 @ f100) | New `fcabr` package: scenario search over P05/P20/P50 with weights 0.5/0.3/0.2, a dash.js rollout model, J = VMAF − 40·stall + 2·min(buffer, 20), no abandonment. | 10/10 primaries Holm-significant in all 8 cells, but **no cell holds the gate**. Smoothness vs Fugu is −0.040 to −0.061 dB. Best min z 3.67, pick 3.39 (R14_RESULT:7-16). sw15 scored 8/12 in the browser (DECISIONS:165-169). | Slow windows: 195 J regret per window and 67.3% oracle agreement (x2 MISTAKES §1). VMAF vs Fugu −0.434. |

## 2) What worked and what regressed

**Worked and kept:**
- **Physics v5.** Simulated rebuffer matches real: 2.73 vs 2.74 s (PARTB8:724-727).
- **Tuning on real observe-only data in R11.** It was the only release-to-release change that turned a browser FAIL into a PASS (RP10 48/48).
- **R14's rollout model.** M=0 player-model errors across 58,800 decisions.
- **Never-abandon plus j2.** +0.712 pooled VMAF.
- **Clean f100 forecaster pool, mode-c Fugu, and the 6000/6000 bit-identical package.**
- **Chain feasibility (rw).** Stall from up-replacements at 3–9 s of buffer fell from 119.4 to 32.0 s (STALL_r2).

**Regressed:**
- **r10b was frozen even though its real-pilot QoE edge had fallen** from +0.067 to +0.026 (LEDGER:348).
- **r10c regressed:** 285/288/262/241 (LEDGER:351).
- **Graded refetch lost twice** (R12, r13a).
- **sw15** went from 12/12 in the simulator to 8/12 in the browser.
- **R14 dropped abandonment and with it the stall edge vs BOLA** (z 0.07).
- **The F1 GRU/TCN forecasters:** −44% slow pinball offline, but −0.52 and −0.62 VMAF in the loop (L481).
- **Margins shrank between simulator and real every time:** R9 +0.049 → +0.013; R13 P.1203 +0.035 → +0.003.

## 3) The ML's weak decisions and why

1. **Abandonment tuned on simulated progress (R9–R13, sw15).**
   - The simulator's in-download progress is smooth; the browser's is bursty (q10 of 0.63 at second 1).
   - The trigger has no buffer guard, so false alarms fired with a median 8 s of buffer left. Every refetch was hard-coded to rung 0 (abandon10.py:79-80; abandon11.py:89-91).
   - The 239 affected windows carry 180% of the RP9 QoE gap (LEDGER:370-371).
2. **Risk set by a knob, not by calibration.**
   - R9–R13 fitted a per-seed stall price to reach TTP-MPC +0.075 in simulation, a margin thinner than the ~0.04 simulator-to-real shrink.
   - R14's fixed weights 0.5/0.3/0.2 differ from the true masses (~.125/.225/.65). As a result P05 decides 81% of disputed decisions.
   - Missed or too-small up-switches make up 36.5% of slow regret and 58.6% of normal regret (MISTAKES §2).
3. **Replacement chains (R14).**
   - An up-switch at ≥1.5 segments of buffer re-requests the buffered segments, and J credits their upgraded VMAF.
   - Replacements are never abandoned, and the comonotone P05 path prices the commitment only on average.
   - 16% of slow replacements are wasted, which is 28% of slow stall (MISTAKES §1, §4.1).
4. **Flips between adjacent rungs.**
   - The forecast level is the median of the last 8 goodputs, so one sample shifts the whole fan. When the scenario argmaxes disagree, the combined score is flat.
   - The result is 1224 slow reversals, 12% of slow regret. About half of them are forecast-supported.
5. **The forecaster is weak where decisions are made.**
   - The pinball loss weights every tau and horizon equally (capacity6.py:28-49).
   - The RTT floor reads ~0.56× true capacity at rung 0 (AUDIT_ML_DEEP:17).
   - Slow P05 coverage is 0.0606 (R14_RESULT limitations).
   - 80–85% of slow regret is information the model could not have. D1 needs a 0.5 blend toward the true trace to win; TCP_INFO adds the equivalent of only 0.043 (LEDGER_X1:93).
6. **The smoothness metric mostly measures which rungs are played.**
   - Holding one rung already scores 0.48–1.18 dB of |ΔSSIM| (ssim_table.json). The ML scores 0.739 with 3.78 switches per session; Fugu scores 0.675 with 13.33.
   - So the ML's gap to Fugu comes from playing lower rungs, not from switching too much. The ML gets more conservative and smoothness gets worse: −0.064 at lam 40, −0.069 at lam 160 (stand-in GATE.md).

## 4) R15 design: ranked changes after the critiques

**Binding constraints.** The owner fixed the base (DECISIONS:364). R15 must target RobustMPC and Fugu on Yin QoE, rebuffer, VMAF and smoothness, with no new losses vs the dash.js rules, in a clean modular package (DECISIONS:369-373). Every lever is a config flag; with the flag off, output must be bit-identical to the R14 pick.

| # | Change | Verdict | Justification |
|---|---|---|---|
| 1 | **R15-0 base:** f100 + train15x, rq map calibrated out of fold by recording, imod estimator kept. | **KEEP** | Owner rule. Forecast information is the main source of regret. Also measure the learning curve (f25/f50/f100/f100+15x), since only f100 exists (W3 LEDGER:408,413). |
| 2 | **Modular split** (forecaster / risk / objective / planner / player model / config). | **KEEP, first and gated** | Owner-mandated (17:31Z). It must reproduce the R14 pick 6000/6000 and pass browser parity before any lever is measured. The critics' cost objection is accepted as schedule cost, not as a reason to skip. |
| 3 | **rw-soft a0.5 / a0.25 as candidate cells.** | **KEEP as existing cells, not as a new lever** | Best f100 min z (3.67 / 3.65) and it targets replacement waste. Judge it by min raw z over the 10, not by the retired VMAF-vs-Fugu/rebuffer-vs-BOLA frontier rule (W3 LEDGER:415). Before adopting it, check the non-excluded total_bytes vs BOLA cell (Holm 1.7e-9 on the stand-in). |
| 4 | **Smoothness term in J,** kbps- or SSIM-aligned. | **CONDITIONAL (Stage 0)** | Smoothness blocks every cell, but closing the 0.055 dB gap at Fugu's efficiency costs ~224 Yin (z ~4.4 → ~2.2). Run it only if Stage 0 shows the switching part (not the rung-mix part) explains at least half of the gap and the ML can be at least 3× more Yin-efficient per dB than Fugu. |
| 4b | κ_y Yin switch term in VMAF units. | **DROP** | Wrong units: the Yin primary is bitrate-based (yin_qoe.py:34-35). The ML already has 3× less switch magnitude than Fugu. |
| 5 | **Confidence-aware fallback** (BOLA-like caution when the forecast fan is wide). | **SCREEN ONLY, low prior** | Owner candidate. Evidence against: slow bands are calibrated but which scenario to trust is not identifiable from the inputs (imitation R0); change-point reset scored −0.096; the hazard guard landed on the frontier. More caution lowers rungs, which worsens missed up-switches (H1) and smoothness. Kill it if D300 paired deltas on rebuffer vs ThroughputRule, Yin vs Fugu or smoothness are worse. |
| 6 | Five-seed ensemble. | **DROP** | It collapses the imod estimator to one model and kills the registered held-out-instance re-check (DECISIONS 14:34Z). It also does not address input sensitivity. |
| 7 | "Fix" of the replacement state record. | **DROP as a fix; Stage 0 count only** | `rungs[i]` is documented as the latest request (controller.py:13-14). The observation has no landed flag, and x2 found the executed rung equal to the chosen rung in 100% of decisions. |
| 8 | Chance-constrained aggregation (b replaces lam). | **DROP** | It duplicates rw, and moving weight toward P50 relaxes the binding rebuffer vs ThroughputRule test. CVaR and imm are already killed. |
| 9 | Re-add abandonment (planner-owned, E1). | **DROP for R15** | Every abandonment rule picked in the simulator failed in real play (§3.1). Revisit only after an observe-only browser check. |
| 10 | Regime or outage-hazard logic, hysteresis, F1 sequence forecasters. | **DROP** | Measured negative or on the frontier (LEDGER_X2 HZ/HYS; L481). |

**Structural limits, stated up front:**
- Yin vs Fugu z is limited by Fugu's own variance (SE 102), not by the ML's decisions.
- VMAF vs Fugu (−0.434) requires forecast information the controller does not have (D1).
- R15 may therefore end as an honest negative. Changing the gate is the owner's call before CONF, not something R15 should engineer around.

## 5) Experiment plan and release comparison protocol

**Stage 0 (no simulation, from committed SEL logs and ssim_table):**
- Split the ML's and Fugu's |ΔSSIM| into a rung-mix part and a switch part, separately for slow and normal windows. Compute Fugu's dB-per-Yin ratio and an offline re-pick bound on the ML's own traces. This decides #4.
- Count the decisions #7 would affect.
- Run the out-of-fold pinball and coverage pre-filter for R15-0. Offline gains never promote a forecaster on their own (the F1 precedent).

**Stage 1 (D300: 150 slow / 150 normal, 5 seeds, imod), at most 6 cells:**
- Cells: R15-0, R15-0 + rw-soft a0.5 and a0.25, #4 at two κ values (only if Stage 0 passes), and #5.
- **Decision rule:** paired deltas vs the R14 pick with clustered CIs on the binding metrics (Yin vs Fugu, rebuffer vs ThroughputRule, smoothness vs Fugu and RobustMPC, VMAF vs RobustMPC). Do not use min z here; on D300 it is about half its SEL value.
- **Kill rule:** a cell dies if any binding metric regresses with a CI that excludes 0, or if it does not improve at least one binding metric.

**Stage 2 (SEL 1200 imod):**
- Pre-register at most 3 cells and 1 leave-one-out look; SEL was already used for all of R14's selection.
- Select gate_holds first, then max min raw z.
- Report a paired CI on the min-z difference vs the pick (3.39 vs 3.67 had none). Re-check on the 4 held-out instances.

**Release comparison (identical conditions):**
- **Arms:** R9 = r9i, R10 = r10b, R11/R13 = r11c (one arm), R12 = r12b (descriptive only), R14 = the pick (sw15 as an extra row), and R15.
- **Conditions:** the same sim15 world hash, mode-c Fugu, VMAF/SSIM tables, K76, windows, seeds and imod rule.
- **Old releases** run through a policy wrapper. Their parity is verified only in their original simulators, because they were tuned for 4.004-s segments and linear QoE; this is disclosed as a transplant.
- **Metrics:** the 10 primaries, the excluded cells (descriptive), the secondary/regime/tail family, smoothness, switches and reversals, stall p90/p99/max, and replacement bytes.
- **Gating:** only R15 vs the R14 pick decides advancement. R9–R13 are reported descriptively, so a mis-tuned transplant cannot veto R15 or wave it through.

## 6) Gate before any comparator or browser run

Comparator re-runs, CONF and browser runs all wait until every condition below holds:
1. The modular package reproduces the R14 pick bit-for-bit (6000/6000) and browser parity has 0 mismatches.
2. On SEL, R15 is paired-better than the R14 pick on at least one binding metric, with no significant regression on the 10 primaries, smoothness or stall tails.
3. The result repeats on all 4 held-out instances.
4. The registered gate holds on SEL: all 10 Holm-rejected, no comparator significantly better on the non-excluded secondaries, and z ≥ 4 on all 10.

Committed comparator SEL rows can be reused only if the sim15, media and Fugu-pin hashes match.

Then CONF is a single simulator look. Browser runs come only after CONF (DECISIONS 14:30Z), and R15 needs a measured browser rebuffer calibration (r_ml), which R14 never had.

If smoothness turns out infeasible at an acceptable Yin cost, R15 stops before CONF and reports that.