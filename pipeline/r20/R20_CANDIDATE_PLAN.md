# R20 candidate development plan

Date: 2026-11-12. Label: plan. Status: proposal for the owner; nothing in it has been run by me.
Written from three design proposals (planner, forecast, robust), three reviews and four diagnosis reports under `/home/user/r20_work/`.

What I checked myself for this plan (everything else is taken from the reports and reviews):
- The variant modules and overlays exist: `design_forecast/.../variants/r20_fcuse.py` (+ `configs/r20fc/fc_bufw_p80.json`, `fc_bufw4.json`, `fc_bufw5.json`), `design_planner/.../variants/r20_plan.py`, `design_robust/.../variants/r20_robust.py` (+ `configs/r20rob/rb_evt15_l700.json`, `rb_t20.json`).
- `/home/user/r20_work/simrun/run_variant.sh` and `score_variant.py` exist; the scorer already has `any_stall`, `stall_count`, `vmaf_mean`, `p1203`, `startup_s`, `switches` and tail rows (`stall_s p99`, `startup_s p99`).
- Simulator rows carry `vmaf_p5`, `p1203_o46`, `yin_qoe`, `stall_s`, `total_bytes`; `windows.json` carries `recording` for clustering.
- R19 pre-registration margins (lf/r19-kit `pipeline/r19/R19_PREREG.md`): non-inferiority 0.25 s start-up, 0.05 stalls, 1.0 VMAF p5; recording-clustered paired bootstrap, B = 10,000.
- I ran no simulator and no browser session. Free disk is 5.2 GB.

## 1. Summary

- **One mechanism carries R20:** scenario weights that depend on buffer level. All three reviewers kept it (scores 7 / 7 / 7). It raised slow-network QoE by about 6-9% and VMAF by about 0.2 in the simulator, on both halves, and its cause was also seen in browser histories.
- **Expected size, stated honestly:** +6% to +9% slow QoE for the clean candidates; about +13% only for the trade candidate R20d, which pays with worst-segment quality and switches. Normal networks: +0.2% to +0.7%. The headroom study puts the normal-network ceiling at +1.1% on the R19 ladder, so a large normal-network win must wait for a higher ladder.
- **No untouched R19 data is left for this family.** Half B was already viewed on subsamples (3 forecast settings, 7 planner settings). The full half-B run is a check with known shrinkage risk; the browser pilot is the real check; confirmation needs never-used windows.
- **Four candidates**, all built on one merged implementation:

| Name | What it is | Role | Reviews (keep) |
|---|---|---|---|
| R20a | Buffer-aware weights, optimistic end only, with a P80 scenario (`fc_bufw_p80`, frozen) | Base, VMAF-clean | 3 of 3 |
| R20b | Two-sided weights: one operating point picked on half A by a written rule | Stronger gain, stall offset | 2 of 3 |
| R20c | Chosen weights (a or b) + one low-capacity stall lever | Stall share and stall tail | add-on in 2 of 3 |
| R20d | Chosen weights + bitrate bonus in the utility table | High-gain trade arm; needs owner's written trade margins | 2 of 3 |

- **Not candidates:** R20-V (stalls worse on both halves), R20-S as a bundle (folded into R20c), `fc_rescue2` (dropped), uniform stall price 80 (do-not-retry family; tested only as an ablation inside R20d).
- **Two engineering items outside the candidate count:** the 20 s request-timeout model in the simulator with the T20 rescue as disclosed tail protection, and a warm-up call for the k=1 decision.

## 2. Common implementation (step 0)

- **Work tree:** `/home/user/r20_work/cand20/tree`, a copy of `/home/user/r20_work/simrun/tree` (export of lf/r19-sim; R19n tree hash 4c6f982e must stay unchanged).
- **One new family module** `pipeline/r14/fcabr/fcabr/variants/r20.py`, registered in `variants/named.py` (2 lines, same as `r20_params`). Overlays in `variants/configs/r20c/`. No top-level `fcabr/*.py` is edited.
- **Levers in the overlay**, each absent by default:
  - `bufw` : taken from `r20_fcuse.py` (class `FcRisk`): `b0`, `b1`, `w_lo`, `w_hi`, `min_k`, `extra_q`.
  - `lowcap` : merged from `r20_plan.py` (`StallLowMixin`, per-second price) and `r20_robust.py` (`EventBatch`, per-event price): `gate` (`hm3` or `level8`), `kbps`, `form` (`per_s` or `event`), `price`.
  - `util_alpha` : from `r20_plan.py` (bonus on `BatchSearch.vmaf`).
  - `set` : parameter overlay from `r20_params.py` (used only for ablations).
  - `rescue.t20` : from `r20_robust.py`; stays off until section 6 is done.
- **Off-identity test (required before any tuning run):** overlay `r20_off` (no lever) and `r20_same` (R19n values set explicitly) must give 0 differing rows against the committed R19n rows on 400 windows (200 slow + 200 normal, ids from both halves). Command: `./run_variant.sh r20_off @ids_ident400.txt runs/ident_off 4 && python3 tools/cmp_rows.py runs/ident_off/r20_off.jsonl r19n`.
- **Port check:** the merged module must reproduce the authors' stored rows exactly on 100 windows each for `fc_bufw_p80`, `fc_bufw5`, `rb_evt15_l700` and `q_bw`. A mismatch stops the plan until explained.
- **Decision latency:** time `decide()` over 2,000 logged decisions for 3 and 4 scenarios. R19n had p99 29.5 ms of a 50 ms budget. If p99 with 4 scenarios exceeds 45 ms, R20a-d use a three-scenario form (weights moved onto P50) and the plan restarts at step 1 with that form.
- **Run and score commands** (all runs):
  - `cd /home/user/r20_work/cand20 && ./run_variant.sh <cfg> A runs/<cfg>_A 4` (use `A:slow` for slow-only tuning runs, `B` for the check).
  - `python3 score_variant.py runs/<cfg>_A/<cfg>.jsonl --half A --b 10000 --seed 20050 --json runs/<cfg>_A/score.json`
  - A small add-on `tools/tails.py` (to write) adds: share of sessions with over 5 s of stall, `vmaf_p5`, bytes, per-capacity-bin stall time (under 1, 1-3, 3-6.6, 6.6-20, over 20 Mbps mean capacity).
- **Run ledger:** every run is appended to `/home/user/r20_work/cand20/RUNS.md` (config, ids, tree hash, command) before its score is read. The number of settings tried on half A is reported with the result.

## 3. Candidates

### R20a: buffer-aware weights with a P80 scenario (base)

- **Change.** During playback, for decisions k >= 3 and outside the R19n start ramp, scenario weights over P05/P20/P50/P80 are `w_lo + a (w_hi - w_lo)`, `a = clip((buffer_s - 6)/5, 0, 1)`, `w_lo = [0.5, 0.3, 0.2, 0]` (R19n), `w_hi = [0.15, 0.25, 0.35, 0.25]`. At 6 s of buffer or less the controller is R19n. Forecaster, objective, ramp and never-abandon are unchanged.
- **Flag.** Overlay `r20a.json`: `{"under":"r19n","bufw":{"b0":6,"b1":11,"w_lo":[0.5,0.3,0.2,0.0],"w_hi":[0.15,0.25,0.35,0.25],"min_k":3,"extra_q":[0.8]}}`. Parameters are frozen now; no tuning.
- **Files.** `variants/r20.py`, `variants/configs/r20c/r20a.json`, `variants/named.py`.
- **Evidence so far** (simulator, 600 slow + 300 normal per half, recomputed by two reviewers): slow QoE +166 / +142 (+6.7% / +5.7%), VMAF +0.24 / +0.20, VMAF p5 unchanged, switches +0.1 to +0.2, bytes +6%; normal QoE +14.5 / +10.7. Cost: sessions with a stall +1.5 points on half B (significant); sessions over 5 s of stall 3.3% to 3.8% on half A.
- **Dev test, half A (even ids):** one full run (1537 slow + 1463 normal). No selection.
- **Check, half B (odd ids):** one full run, scored once against the criterion in section 4.
- **Kill rule.** Kill if on half A or half B: slow QoE gain under +4%; or slow VMAF difference CI not above 0; or stalls per slow session up by more than 0.03; or share of sessions over 5 s of stall higher by more than 0.5 points; or any normal-network do-no-harm margin of section 4 is broken.

### R20b: two-sided buffer-aware weights (one operating point)

- **Change.** Same code as R20a; the low-buffer end is made more cautious and/or the high-buffer end bolder. Three settings, fixed now:
  - `r20b_4` = `fc_bufw4`: b0 4, b1 11, `w_lo [0.65,0.25,0.1,0]`, `w_hi [0.15,0.25,0.35,0.25]`.
  - `r20b_5` = `fc_bufw5`: b0 4, b1 10, `w_lo [0.65,0.25,0.1,0]`, `w_hi [0.1,0.2,0.3,0.4]`.
  - `r20b_5h` (new, isolates the bold end): b0 6, b1 10, `w_lo` = R19n, `w_hi [0.1,0.2,0.3,0.4]`.
- **Note.** The cautious `w_lo` applies only for k >= 3 during playback; earlier decisions are R19n's.
- **Flag / files.** Overlays `r20b_4.json`, `r20b_5.json`, `r20b_5h.json` in `configs/r20c/`; no new code.
- **Evidence so far** (600 + 300 per half): `fc_bufw5` slow QoE +221 / +190 (+8.9% / +7.6%), VMAF +0.23 / +0.19, stalls per session -0.048 / -0.032 (CI includes 0), VMAF p5 -0.21 / -0.40, switches +0.5, bytes +7 to +9%. `fc_bufw4`: QoE +165 / +142, stalls -0.088 / -0.048, VMAF p5 -0.19 / -0.34. Stall results are to be read as "not worse", not "better".
- **Dev test, half A:** three full half-A runs. Selection rule, fixed now: among settings with slow stalls per session not above R19n (point estimate <= 0), slow share of sessions with a stall not above R19n + 0.5 points, and slow VMAF p5 loss under 0.3, take the largest slow QoE gain. If none qualifies, R20b is dead and R20a carries the family.
- **Check, half B:** one full run of the selected setting only.
- **Kill rule.** As R20a, plus: kill if slow VMAF p5 falls by more than 0.5 on half B, or if R20b is not better than R20a on half B by at least +1% slow QoE or at least -0.02 stalls per slow session (then R20a, the simpler one, is kept).

### R20c: chosen weights + one low-capacity stall lever

- **Purpose.** Target the under-1-Mbps stall chains where the dash.js rules beat R19n in the browser (under 500 kbps: 4.4 s of stall against 0.8-0.9 s). It is a stall-for-quality trade in a narrow state, not a source of QoE gain. Every earlier caution lever failed its browser VMAF guard, so the browser screen decides.
- **Change.** On top of the weights chosen from R20a/R20b, at decisions where recent goodput is low, the planner's stall cost is raised. Two forms, fixed now:
  - `lc_s`: stall price 120 per second when the harmonic mean of the last 3 goodputs is under 1000 kbps (from `q_bwe`).
  - `lc_e`: 15 VMAF points per stalling request when the median of the last 8 goodputs is under 700 kbps (from `rb_evt15_l700`). The event price also applies to the 0.36 s quality-change dead time at near-empty buffer; that is stated in the description.
- **Flag / files.** Overlays `r20c_s.json`, `r20c_e.json`; code is the `lowcap` lever of `variants/r20.py`.
- **Evidence so far.** `rb_evt15_l700` alone, full slow halves: stall time -0.101 s (A) / -0.040 s (B), stalls 0.855 to 0.660 / 0.634 to 0.550, share with a stall -1.1 / -1.0 points, VMAF -0.10 / -0.04, VMAF p5 -0.37 / -0.28, QoE +3.9 / +2.9; all 3000 normal rows identical to R19n. `stall_low` on 320-window samples: stall time -0.205 s (A), -0.05 s (B, CI includes 0), VMAF p5 -1.26 / -0.92. The two were never run on the same windows or on top of the weights.
- **Dev test, half A:** two runs on `A:slow` (1537 windows), one per form, on top of the chosen weights. Selection rule: the form with the larger reduction in slow share of sessions with a stall, subject to slow VMAF p5 loss (against the weights-only candidate) under 0.4 and mean VMAF loss under 0.10. No threshold tuning beyond these two fixed settings. Then one full half-A run of the selected form (normal windows must be row-identical to the weights-only candidate; any difference above 1000 kbps capacity level is a bug).
- **Check, half B:** one full run.
- **Kill rule.** Kill if on half B, against the weights-only candidate: slow share of sessions with a stall does not fall by at least 0.5 points and stalls per session by at least 0.05; or mean slow VMAF falls by more than 0.10; or VMAF p5 by more than 0.4; or any normal row differs. If killed, the weights-only candidate stands.

### R20d: chosen weights + bitrate bonus (trade arm)

- **Purpose.** The only route in the proposals to a double-digit slow QoE gain (+13% in the bundle R20-U). It re-aims the planner at the bitrate-linear QoE metric. Reviews split 2 keep / 1 reject. It is carried only as a separately declared arm, and it can be chosen only if the owner signs the trade margins of section 4.3 before any R20d run.
- **Change.** The search's utility table becomes VMAF + alpha x (rung bitrate in Mbit/s), on top of the chosen weights. The stall cost of the bonus (+0.12 to +0.16 s on devA without an offset) must be paid by the two-sided weights or by R20c's lever, not by a uniform stall price.
- **Settings, fixed now:** `r20d_1` alpha 1.0; `r20d_2` alpha 2.0; ablation `r20d_2s80` alpha 2.0 with stall price 80 (the original bundle, reported for transparency, eligible only if it also meets every trade margin).
- **Flag / files.** Overlays `r20d_1.json`, `r20d_2.json`, `r20d_2s80.json`; code is the `util_alpha` lever of `variants/r20.py`.
- **Evidence so far** (bundle `q_bwu2s80`, 640 slow + 160 normal pooled, recomputed by two reviewers): slow QoE +321 (+13.1%) [288, 355], VMAF +0.27, stall time -0.04 s [-0.14, +0.05], share with a stall +0.9 points, VMAF p5 -1.8, switches +3.0 (6.5 to 9.5; ThroughputRule 9.6 in the simulator), bytes +15%; normal QoE +41, one of 160 normal sessions gained a stall. Weights alone gave +120 of the +321.
- **Dev test, half A:** three runs on `A:slow`; selection rule: largest slow QoE gain among settings meeting all trade margins of section 4.3 on half A; then one full half-A run. Report each lever's share (weights only, + bonus, + stall 80).
- **Check, half B:** one full run.
- **Kill rule.** Kill if on half B: slow stall-time CI wholly above 0; or slow share with a stall up by more than 1.0 point; or stall time in the 3-20 Mbps bins up by more than 0.15 s; or slow QoE gain under +10% (below that the clean arms are preferred); or VMAF p5 or switches beyond the signed trade margins; or any normal-network margin broken.

## 4. Development criterion (to register in DECISIONS.md before any run)

### 4.1 Data, estimator, reporting

- **Data.** R19 windows, simulator only at this stage. Half A = even window ids (1537 slow, 1463 normal): all tuning. Half B = odd ids (1463 slow, 1537 normal): one run per candidate, after its settings are frozen.
- **Disclosure.** Half B is not untouched: subsamples of it were seen for 3 forecast-family and 7 planner-family settings. Each half-B table also shows the result on "B-unseen" (odd ids not in `design_forecast/out/ids_B_fc.txt` or `design_planner/ids_devB.txt`) as a sensitivity; it has no pass/fail role.
- **Estimator.** Paired difference candidate minus R19n per window (committed R19n rows in `/home/user/desc_work/sim`), mean per stratum, recording-clustered bootstrap, B = 10,000, seed 20050, two-sided 95% interval. All sessions of the stratum are used (the simulator has no missing sessions).
- **Metrics (per stratum, slow and normal, never pooled for a decision):** share of sessions with a stall; mean VMAF; P.1203 (O.46); stalls per session; start-up time; switches per session. Reported alongside, with intervals: Yin QoE, stall time, VMAF p5, delivered bitrate, bytes, share of sessions over 5 s of stall, p99 stall time, p99 start-up, and all of these against the four comparators.
- **Both halves.** A threshold must hold on half B. On half A the point estimate must have the same sign for every "better" condition. A candidate passing A and failing B is not chosen.

### 4.2 Clean pass (default route)

A candidate passes if all of the following hold in the simulator on half B.

Better than R19n, slow networks (all three):
- mean VMAF: difference >= +0.15 and interval lower bound > 0;
- Yin QoE: difference >= +4% of R19n's slow mean and interval lower bound > 0;
- P.1203: interval lower bound > -0.01 (not worse), reported with its point estimate.

Do no harm, slow networks:
- share of sessions with a stall: difference <= +1.0 point and interval upper bound <= +2.0 points;
- stalls per session: difference <= +0.02 and interval upper bound <= +0.05 (the R19 margin);
- stall time: interval upper bound <= +0.10 s; share of sessions over 5 s of stall <= +0.5 points; p99 stall time <= R19n's x 1.10;
- start-up time: interval upper bound <= +0.02 s; p99 start-up <= R19n's + 0.10 s;
- switches per session: difference <= +1.0;
- VMAF p5: difference >= -0.5.

Do no harm, normal networks:
- mean VMAF and P.1203: interval lower bounds >= -0.02 and >= -0.005;
- share of sessions with a stall <= +0.1 point; stalls per session <= +0.002;
- start-up: interval upper bound <= +0.01 s; switches <= +0.1; Yin QoE lower bound >= -5.
- A gain in normal networks is reported but not required (ceiling about +1.1% on this ladder).

Against the comparators (descriptive guard): on half B the candidate must keep every sign of R19n's advantage over ThroughputRule and BOLA on share of sessions with a stall, stalls per session, VMAF and switches.

### 4.3 Trade pass (R20d only; valid only with the owner's signed margins dated before the first R20d run)

Same as 4.2 with these replacements, slow networks: Yin QoE >= +10%; VMAF p5 >= -1.0 (the R19 non-inferiority margin; the bundle measured -1.8 and would fail); switches <= +3.0 and the candidate's switches stay at least 30% below ThroughputRule's on the same windows; mean VMAF difference lower bound > 0. Stall and start-up margins are unchanged. If the owner does not sign, R20d is not run.

### 4.4 Choosing among passers

1. A clean passer is preferred over a trade passer unless the owner states in advance that the trade arm takes priority when both pass.
2. Among clean passers: first those whose slow share of sessions with a stall is not above R19n (point estimate <= 0); within that group the largest slow Yin QoE gain on half B.
3. If two candidates are within one bootstrap standard error on that gain, the one with fewer levers wins (R20a before R20b before R20c).
4. The simulator choice is provisional. The first- and second-ranked passers both go to the browser pilot (section 5), and the pilot criterion decides. If the first fails the pilot and the second passes, the second is chosen.

### 4.5 If none passes

If no candidate passes the simulator criterion and the browser pilot, **R19n goes to R20 unchanged** (same tree 4c6f982e), and R20 is then a replication on new windows and, if media allow, a new ladder. No threshold in this section is changed after a half-B result has been seen; any later change is logged as a deviation and the earlier result is kept.

## 5. Browser smoke and pilot on already-used windows (required before any freeze)

The R19 lesson: a trigger that fired in 69% of simulated windows fired in 1 of 40 in the browser. No candidate is frozen on simulator results alone. I cannot run browser sessions under this task's rules; these are steps for the owner's go-ahead.

**Step 5.1: mirror in the decider.** Port the chosen levers to `realdash14/decider14.py` (they need only `buffer_s`, `k` and completed-download goodputs, which the decider already receives). Replay check: feed the logged R19 browser histories (`ml_calls.json`) with levers off; decisions must equal the logged R19n decisions.

**Step 5.2: smoke, 40 already-used windows** (25 slow, 15 normal; seeded pick from half A; R19n and the candidate interleaved, 1 replay). Pass conditions:
- 0 harness errors; identity (levers off equals R19n) holds;
- lever activity matches the simulator: share of decisions with `a > 0`, and with the low-capacity gate on, each within a factor 1.5 of the simulator on the same windows;
- in windows where no lever was active, decisions are identical to R19n;
- decision latency p99 <= 50 ms;
- normal windows: no new stall, VMAF not lower.
A failed smoke sends the candidate back to design; it is not "fixed" by changing the criterion.

**Step 5.3: pilot, 260 already-used windows, 2 interleaved replays per arm**, arms R19n + first-ranked + second-ranked candidate. Windows by seeded draw: 120 slow at 3-20 Mbps mean capacity (where the gain and the stall risk are), 50 slow under 1 Mbps (where the low-capacity lever acts), 30 other slow, 60 normal (30 of them under 20 Mbps). Analysis: paired candidate minus R19n, mean over replays, recording-clustered bootstrap.
- Pilot pass: slow VMAF difference > 0 and Yin QoE gain >= half the simulator's half-B gain; slow stalls per session interval upper bound <= +0.10 and share of sessions with a stall <= +2.0 points (point); share over 5 s of stall not higher by more than 1.0 point; start-up difference <= +0.03 s; normal: no margin of 4.2 broken at the point estimate.
- For R20c additionally: in the under-1-Mbps windows, stalls per session fall and VMAF loss is under 1.0.
- Background for the margins: R19n's browser stall time is about twice the simulator's in the 2.5-7 Mbps delivered-bitrate bins (reviewer 3), and browser/simulator stall ratio for the ML arm was 1.49 in R16.

**Step 5.4: freeze** only after 5.2 and 5.3 pass; then pre-register R20 for never-used windows, with the kill criteria written before the draw.

## 6. Engineering items outside the candidate count

- **20 s request timeout in the simulator.** dash.js aborts a media request after 20 s and restarts from byte 0 (`fragmentRequestTimeout: 2e4`, confirmed by all three reviewers); the simulator has `MAX_DOWNLOAD_S = 600`. Add the timeout and 1 s retry to sim15 as an option for all arms, validate on the 8 logged events (windows 65, 490, 1970, 2014, 2543, 2631, 3523, 5435). This matters for every candidate here, because all of them put more top-rung requests in flight. It changes the simulator, so comparator rows must be re-run with the option on (about 40 min on 4 idle cores for all four) and the option is reported as a sensitivity, not as the main simulator.
- **T20 rescue** (`rb_t20`, start second fixed at 15, no further tuning). Tail protection only; a disclosed reopening of abandonment (do-not-retry list). It may be attached to the chosen candidate only if: the timeout simulator shows stall time and QoE not worse on half B; it fires in under 1% of slow sessions and in no normal session; and the pilot logs every firing. Evidence today is an offline replay on 13 events (160 s to 44 s of stall), in-sample. Outcome registered as descriptive (longest single stall, sessions with a stall over 20 s). The segment-0 extension is left out.
- **k=1 decision latency.** Measure compute against HTTP round trip for the first decision call. Add one warm-up decision at session creation (no decision changes; removes the 0.4 s first-call p99). A lookup table is built only if compute dominates, as an exact cache with live fallback. Reported as a start-up fix, separate from the algorithm.

## 7. Schedule on this machine (4 cores, 15 GB RAM, 5.2 GB free disk)

Measured cost (simrun report): R19n 0.91 CPU-s per slow window, 0.63 per normal window; half A = about 39 CPU-min, about 10-11 min wall on 4 idle cores (estimate; a clean 4-process wall time was never measured), 30-40 min under contention. With the P80 scenario the forecast author measured about 1.8 CPU-s per window, so a full half is about 90 CPU-min, about 23-25 min wall idle. Scoring takes seconds. Rows are a few MB per run.

| Step | Work | Simulator runs | Wall, idle 4 cores |
|---|---|---|---|
| 0 | Merge module, overlays, identity (400 windows), port checks (4 x 100), latency timing, `tails.py` | about 800 windows | 0.5-1 day of coding; 15 min of runs |
| 1 | Register section 4 in DECISIONS.md; owner signs or declines R20d margins | none | owner |
| 2 | Half A: R20a (1 full), R20b (3 full) | 4 x 25 min | 1.7 h |
| 3 | Half A: R20c (2 slow-only + 1 full), R20d (3 slow-only + 1 full) | 5 x 12 min + 2 x 25 min | 1.8 h |
| 4 | Freeze settings in RUNS.md; half B: one full run per surviving candidate (at most 4) | 4 x 25 min | 1.7 h |
| 5 | Tables, per-bin and tail reports, comparator signs, B-unseen sensitivity | none | 2 h |
| 6 | Timeout option in the simulator, 8-event validation, comparator re-run, T20 on both slow halves | about 40 min + 2 x 12 min | 0.5-1 day of coding; 1.1 h of runs |
| 7 | Decider port, replay identity, smoke (40 windows), pilot (260 windows x 3 arms x 2 replays = 1,560 sessions) | browser, owner's harness | not measured by me; at about 2.5 min per session and 4 parallel lanes roughly 16 h, if the harness allows 4 lanes |

Total simulator wall time is about 6.5 h on an idle machine, 2-3 times that if other jobs share the cores. Realistic calendar: 2 working days to the half-B result, 1 more for the timeout work, then the browser pilot. Only one process may load `sel_logs.pkl.gz` at a time (5 GB).

## 8. What must wait for new media (higher ladder)

- **Any large win in normal networks.** On the R19 ladder the ceiling is +1.1% QoE (+0.3% above 20 Mbps). A top rung of 16-25 Mbit/s is needed for 35-54% of normal windows to be capacity-limited (practical criterion); 8-12 Mbit/s is not enough.
- **Real media first.** One real title (Tears of Steel 4K master, 6.7 GB zip) needs a host with at least 30 GB of free disk; this machine has 5.2 GB. Estimate 3-10 h per title for encode + VMAF + SSIM. VMAF must be measured against the 2160p master with the 4K model; with a 1080p-referenced table R19n lost about 30% QoE in the synthetic study.
- **Levers that only make sense there:** byte price off or capacity-dependent (at the current price the planner refuses the new rungs), end-buffer cap, re-expressed k=2 ramp thresholds, rebuilt SSIM switch table, large-segment collapse protection (T20 or a forecast-relative rescue; 4 MB segments raised stall time from 0.67 to 1.77 s in the synthetic study), title-aware configuration, a ladder-aware simulator and comparators (about six hash-pinned or asserted places), P.1203 above 1080p.
- **Owner decisions before that pre-registration:** the Yin stall weight (3000 becomes cheap relative to bitrate on a 16-25 Mbit/s ladder), the VMAF model, title assignment per window, and whether the fixed start rung 2 stays (freeing it is the only +4.5% lever in normal networks).
- **Until then:** higher-ladder work stays on synthetic tables in the mini-simulator (`/home/user/r20_work/conditions/scripts/minisim.py`), bracketing both quality assumptions, and is never reported as R20 evidence.

## 9. Open points and limits of this plan

- All gains quoted are simulator-only, on subsamples (320-600 slow windows per half) except the low-capacity event price (full slow halves). Expect shrinkage on full halves and again in the browser.
- The clean criterion's stall-share margin (+1.0 point, upper bound +2.0) is tighter than what R20a showed on its half-B subsample (+1.5 points [0.7, 2.7]). R20a may fail it; that is intended, since stall share is R19n's clearest advantage (14% against 29%). The owner can change the margin now, before any run, not after.
- The 4% QoE and 0.15 VMAF thresholds are my proposal, set below the subsample estimates to allow for shrinkage; they are not derived from a power calculation.
- Browser lane count and session time were not measured; the pilot duration in section 7 is an assumption.
- The merged module does not exist yet; the three source modules were written by different agents against copies of the same tree, and the port check in section 2 is the guard against a merge error.
