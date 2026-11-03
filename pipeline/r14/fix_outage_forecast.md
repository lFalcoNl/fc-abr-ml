# R14 fix candidate: a better outage forecast (planner entry and trigger entry)

Author: research engineer, R14 audit (2026-11-03). Files: `pipeline/r14/fix_outage_forecast.md` (this), `pipeline/r14/exp_outage_forecast.py`
(experiment), `pipeline/r14/outage14.py` (model code), results in `pipeline/r14/results_outage_forecast/`. Nothing in the main checkout was
edited; `python3 -B pipeline/lock_r13.py check` prints `R13.lock OK` and `git status --short` in the main checkout is empty after all runs.

## Verdict (read this first)

**Not viable. The candidate is rejected on development data; r11c stays.** Three pre-stated checks, all run, decide it
(`gate_status()` in the script, written before the first number was seen):

| check | result | gate |
|---|---|---|
| E1. Does any new causal signal (RTT precursor, time) add foresight to the capacity history the forecaster already has? Trace-level ceiling, train6 -> rp9, 147,000 test decisions | collapse within 8 s: AUC with capacity history 0.865 (MLP), with RTT 0.871; **gain +0.0053, 95% CI [-0.0027, +0.0129]**; time adds 0.000; fresh onsets (no dip in the last 8 s, 111 of 906 events) AUC 0.73-0.76, recall at 2% flagged 0.09-0.16 | needs >= +0.01 with CI above 0: **FAIL** |
| E2. How much stall could perfect foresight remove? r11c seed 0 on its 20 stalliest RP9-week windows (98% of that seed's 77.2 rebuffer seconds) | 75.6 s of stall: **35.0 s is the floor** (two outage windows no rung survives), **40.7 s avoidable**; perfect request-time foresight removes all 40.7 s (42 rung changes), worth **0.0044 linear QoE per window** at the metric's own price (16 per second / 49) | avoidable >= 10% of the RobustMPC margin: ok (0.0136 s/window vs 0.0155 s margin) |
| E3. What does caution cost where nothing stalls? r11c seed 0 on 20 evenly spaced RP9-week windows, planner given a hazard with no information | constant p_out 0.003 / 0.01 / 0.03: QoE **-0.018 / -0.043 / -0.333**, bitrate 15.207 -> 15.201 / 15.189 / 14.821 Mb/s | price of an uninformative hazard (0.043 at 0.01) must be below the value of ALL avoidable stalls (0.0044): **FAIL, 10x** |

Findings addressed: **rp13risk-1** (the trigger entry was meant to cut false abandonments, the ML's browser P.1203 loss against BBA);
**planner-1** (what the planner's forecast is worth); context for the stall margins named in AUDIT_PROMPT_R14.md section 4 ("the clairvoyant
bound shows the remaining stalls are outage-driven"). The bound is true but misleading as a lead: see section 3.2.

## 1. The problem and what the record already says

- r11c's stalls on RP9's week (simulator v5, `p11_runs/t15_rp9/rp9.jsonl`, 3000 windows): rebuffer 0.0257 s/window for seed 0 (77.2 s in
  total), 16-26 stalled windows per seed; RobustMPC 0.0412 s/window (53 stalled windows), BOLA 0.0421 (40) (`p10_runs/comps_f0.5/rp9_0_3000.jsonl`;
  recomputed here with `python3 -I`, not copied from a report). 98% of seed 0's stall seconds sit in 20 windows (computed from the same rows):
  the stall tests are decided by a handful of windows.
- The two hardest of them are floor stalls: always playing the lowest rung stalls in outages "no rung survives" (`PARTB8_REPORT.md:137`;
  "about 800 of the ~830 rebuffer seconds on dev6 are outage stalls that every controller suffers alike", `PARTB8_REPORT.md:327`).
- The record says the remaining avoidable stalls are "sudden capacity collapses during a high-rung download, rescued late by the
  abandonment rule" (`PARTB8_REPORT.md:138`), that "the limit is foresight of outages, which no rule trained on in-download progress
  achieved" (`PARTB8_REPORT.md:759-761`), and that "the planner is not the limit, the abandonment decision is" (`LEDGER.jsonl:348`).
- Foresight is already in the controller twice: the forecaster's quantile table (`rcabr9.py` `scores`, risk_tau 0.10 chance constraint) and the
  stall classifier priced into the plan (`rcabr9.py:144-151`; `cand_r10b.json` stall_price 316-720 per unit probability), and the trigger's inputs
  contain the session context (`abandon11.py:75,83`, `abandon9.py:217` `progress_features2`, tail = `features6(context=True)`).
- Extra causal inputs were measured before: on 432,000 TRAIN rows the RTT history left the forecaster's pinball loss at 0.04719 (0.04718 without) and the
  collapse AUC "0.97/0.95 for all three" input sets; "the obstacle is the cost of caution on a ladder with 3-6 Mb/s steps (at base rate ~0.6% even a
  0.97-AUC flag is wrong ~10 times per collapse), not the predictor's ranking" (`LEDGER.jsonl:178`, R-Part-B featval8).

## 2. The change that was designed (new files only)

**Signal.** An outage hazard p_out = P(mean capacity over the next H = 8 s < 0.3 x level | session history), level and label as `LEDGER.jsonl:177`.
Inputs available in the simulator and in the browser without new instrumentation: `features6(context=True)` of the session so far (28 numbers) plus four
RTT precursors (`outage14.rtt_precursors`: inflation of the last and of the worst-of-8 RTT over the session minimum, RTT change between the last
two download pairs, minimum RTT). The real browser additionally has TCP_INFO; that signal belongs to the other candidate (`fix_tcpinfo_planner.md`)
and was deliberately not mixed in here.

**Model.** A logistic head (numpy weights, `outage14.Head`, 32 inputs, trained on a bank of train6 windows 0..1499 rolled out under TTP-MPC, BOLA and
random behaviours with `forecast8.rollout_a1`, labels from the trace's future; positions >= 8000 are TRAIN-select and refused). An MLP is used only
in the trace-level ceiling study (E1).

**Entries (both plug in without editing a locked file):**
1. *Planner entry* `outage14.attach_planner(pol, head, rho, n_hz)`: swaps the class of a built RC-ABR 10 policy for a twin whose `_plan` is
   `rcabr9._plan` with one extra scenario atom: for the first `n_hz` = 2 planned segments the download takes `rtt + size / (rho x level)` seconds with
   probability p_seg = 1 - exp(-lambda x segment), lambda = -ln(1 - p_out)/H; the other atoms are scaled by 1 - p_seg. Networks, prices, filters, fetch
   rule are untouched.
2. *Trigger entry* `outage14.fetch_learned11_hz`: `abandon11.fetch_learned11` with the trigger threshold multiplied by (p_ref / p_out)^gamma clipped to
   [0.67, 1.5] (so the same rule fires earlier when an outage is likely and later when it is not; the steady-rate test, which produces 118 of r11c's 258
   real false alarms per `fix_real_trigger.md` section 3.3, is untouched). `outage14.make_learned11_hz` is the stepwise twin for the real player.
3. How it runs in the existing runners: arms are built from `cand13.specs('r11c')` and `specs13.build` and played with `r13.play_one` (physics v5,
   fill 0.5), exactly as `r13.py`; in the browser the planner entry needs no new player code (the policy is built by `realplayer13/control.py` from
   a spec), the trigger entry needs a `control.py` successor in `realplayer14/` that instantiates `Learned11Hz` (specified, not written).

**Bounds (reads the trace's future, never candidates):** `outage14.fetch_foresight` (perfect foresight at the request: if the planned rung's download
would outlast the buffer, request the highest lower rung that arrives in time, else the lowest; no abandonment, no stale bytes), `abandon9.fetch_oracle`
(R10's clairvoyant abandonment), `outage14.Floor` (always rung 0).

**What is real and what is stub.**
REAL and run: the trace-level study (E1), the three bound arms and the constant-hazard arm (E2, E3), the planner entry, the trigger entry and the
head code path (exercised in the dry run), the bank builder and logistic fit (exercised on 3 windows), bit-exact parity of the `base` arm with RP11's
committed r11c rows (dry step 5, max |rebuffer_s difference| 0.00e+00).
STUB: the head used by the dry run (fitted on 432 rows, 12 events: wiring test only, it is badly calibrated and makes the planner pathologically
cautious); the FULL stages E4 (bank 1500 windows, fit, grid, simulator phase A/B) were **not run** because the gate failed.
NOT DONE: any browser pilot (the fix is rejected before it reaches the real player), a head over real TCP_INFO, the pool comparators, dev6/devcheck
(`windows6_dev6.npz` and the devcheck window file are absent from this checkout: `ls datasets/puffer` shows no `windows6_dev6.npz`).

## 3. Development-data evidence (what was actually run)

All development data: train6 (TRAIN days 2022-01-01..14) and RP9's week `rp9` (burned since `LEDGER.jsonl` R11-start, development data).
No sealed or reserved month was read (`outage14.ALLOWED = {train6, rp9}`; `r9.windows` refuses sealed splits).

### 3.1 E1: how predictable is a collapse, even with the link's whole recent past? (`--run info`, 228 s, numpy + small torch fit, no simulator)

Features of the PAST at second t of a 240 s window, one-second resolution (more than any player sees, so a generous ceiling): A = capacity history
(mean over the last 1-32 s relative to the level, worst second of the last 8, spread, share of dip seconds, time since the last dip, log level);
R = the four RTT precursors on the trace's per-second RTT; T = time in the window. Sampled every 4 s from second 32 to 224. Fit on 6000 train6 windows
(294,000 rows), scored on rp9's 3000 windows (147,000 rows, 906 collapse events at 8 s). Collapse = mean capacity over H s < 0.3 x median of the last 16 s.
`python3 -I exp_outage_forecast.py --run info`, output (`results_outage_forecast/info.json`):

```
H= 4 s  A: AUC logit 0.863 MLP 0.877 recall@2% 0.46 onset-AUC 0.749 | A+R: 0.867 0.877 0.47 0.734 | A+R+T: 0.867 0.877 0.47 0.746
        dAUC(A+R - A): logit +0.0049 [0.0021, 0.0081]   mlp -0.0004 [-0.0059, 0.0042]
H= 8 s  A: AUC logit 0.857 MLP 0.865 recall@2% 0.44 onset-AUC 0.726 | A+R: 0.866 0.871 0.46 0.749 | A+R+T: 0.866 0.871 0.45 0.763
        dAUC(A+R - A): logit +0.0092 [0.0040, 0.0132]   mlp +0.0053 [-0.0027, 0.0129]
H=12 s  A: AUC logit 0.838 MLP 0.845 recall@2% 0.41 onset-AUC 0.667 | A+R: 0.852 0.861 0.43 0.747 | A+R+T: 0.852 0.856 0.41 0.749
        dAUC(A+R - A): logit +0.0139 [0.0066, 0.0209]   mlp +0.0161 [0.0048, 0.0274]
```

(CI: 200 recording-cluster bootstrap resamples, the registered cluster.) Reading: (i) the RTT precursor is real but small, +0.005 to +0.016 AUC, significant only
for the 12 s horizon and the linear model; (ii) time in the window adds nothing; (iii) 53% of rows have no dip in the last 8 s, and on those "fresh onset"
rows only 111 of the 906 events occur (12%): 88% of collapses are continuations the controller already sees, and the genuinely new ones are close to
unforeseeable (AUC 0.73-0.76, recall at 2% flagged 0.09-0.16). Caveats: the label and level differ from featval8's (`LEDGER.jsonl:178` quotes 0.95-0.97 for
the learned 1% quantile on a different bank, with a different definition of level), so the absolute AUCs are not comparable; the comparison A vs A+R is
within this study. This is a ceiling for signals derived from the link itself, not for signals the simulator does not have.

### 3.2 E2: the controller-level ceiling (`--run ceiling`, 20 windows, 31-34 s per arm)

r11c seed 0 (`cand13.specs('r11c')['ml_s0']`, `specs13.build`, `r13.play_one`) on the 20 RP9-week windows where it stalls most (selected on outcome:
these are bounds, not estimates; they hold 75.6 of the seed's 77.2 s, so the other 2980 windows hold 1.5 s). Output:

```
  arm            sum_rebuf_s stalled_w      qoe_lin bitrate_mbps     abandons        p1203  d_qoe_vs_base
  base                  75.6        20       5.4085       8.5497       1.8000       2.8026        +0.0000
  orc_abandon           67.2        15       5.8511       8.7247       1.7000       2.9720        +0.4426
  orc_request           35.0         2       6.4302       8.7337       0.0000       3.1556        +1.0217
  floor                 35.0         2      -0.9282       0.2000       0.0000       1.8095        -6.3367
  const0.01             57.8        13       5.2436       7.8596       1.5500       2.7318        -0.1649
[ceiling] stall seconds: base 75.6 | floor (irreducible) 35.0 | avoidable 40.7 | foresight leaves 35.0 (42 rung changes in these windows)
```

- **46% of the stall (35.0 s: windows 1941 and 964) is the floor**: nothing, including perfect foresight, removes it.
- **Perfect request-time foresight removes all 40.7 avoidable seconds** and moves all 18 avoidable windows to zero stall; this is the
  ceiling for any forecast-driven change of the planner's rung, and it is a ceiling for a *perfect* predictor of *this download's* stall, not for an
  outage forecast with AUC 0.87.
- **The clairvoyant abandonment of R10 is not that ceiling.** Under v5 (stale bytes, two round trips) it leaves 32.3 of the 40.7 avoidable seconds
  (removes 8.4) and makes 9 of the 18 avoidable windows stall more than r11c does (e.g. window 653: 4.8 -> 5.7 s). `LEDGER.jsonl:348` ("the planner is not the
  limit, the abandonment decision is") is therefore a statement about foresight *at the second 1 of a running download*; foresight *before the request*
  is worth five times as much, and that is exactly the signal E1 shows to be weak.
- In linear QoE the whole avoidable stall mass is worth 40.66 s x 16 / 49 / 3000 windows = **0.0044 per window**. Its worth for the stall tests is larger:
  0.0136 s/window against r11c's 0.0155 s/window rebuffer margin over RobustMPC on this week (seed 0), and the stalled share would fall from 20 to 2 windows in
  the bound's windows. A realistic head (recall 0.44-0.46 at 2% flagged, E1) would capture at most ~0.006 s/window of that (arithmetic, not verified in the
  closed loop), if it paid nothing for its false flags.

### 3.3 E3: what caution costs (`--run caution`, 20 evenly spaced windows 75, 225, ..., 2925, not selected on outcome)

```
  arm            sum_rebuf_s stalled_w      qoe_lin bitrate_mbps     abandons        p1203  d_qoe_vs_base
  base                   0.0         0      14.7435      15.2071       0.0000       4.3974        +0.0000
  const0.003             0.0         0      14.7251      15.2010       0.0000       4.3974        -0.0184
  const0.01              0.0         0      14.7006      15.1888       0.0000       4.3972        -0.0429
  const0.03              0.0         0      14.4108      14.8214       0.0000       4.3648        -0.3327
```

A planner that believes in a constant 0.3-1% outage hazard (rho 0.1, 2 segments) pays 0.018-0.043 QoE per window and 0.006-0.018 Mb/s of bitrate with no
stall to buy back in typical windows, i.e. 4-10 times the value of every avoidable stall second in the week (0.0044). An informative head redistributes
the hazard instead of adding it, but cannot beat its ceiling: 0.0044 x recall. The break-even is not met by any recall below 1 at this price, and the
asymmetry grows with the hazard (0.03: -0.33). With a calibrated head the DP makes the Bayes-optimal trade under the model, so the realistic outcome is
a small loss from mis-calibration under the v5-to-browser shift rather than a gain (not measured: E4 was not run).

### 3.4 The gate (command and output)

`python3 -I exp_outage_forecast.py --run bank` (any E4 stage) prints, and then stops unless `--ignore-gate` is passed:

```
[gate] E1-E3 gate FAILED: (a) dAUC(RTT) at 8 s +0.0053 CI [-0.0027, 0.0129] -> FAIL; (b) avoidable stall 0.0136 s/window vs 10% of the 0.0155 s margin -> ok;
(c) linear-QoE value of ALL avoidable stalls 0.0044 per window vs the price of a no-information hazard +0.0429 -> FAIL
```

## 4. Expected effect on each primary test (if it were built anyway)

Reasoning from E1-E3, not measured closed-loop. "Margin" = r11c's current margin from `PREREG_R13.md` / the audit findings.

| primary test | direction | rough size | why |
|---|---|---|---|
| rebuffer time, stall count, stalled share vs RobustMPC, BOLA | up, small | at most +0.006 s/window rebuffer (about +40% of the 0.0155 margin), stalled share -0.2 to -0.3 points | ceiling 0.0136 s/window x recall ~0.45; needs a head at the E1 ceiling and a free false-flag price |
| linear QoE vs MPC, RobustMPC, BOLA, Fugu | down, small | -0.02 to -0.04 against margins +0.32 and more | E3; vs TTP-MPC (fairness-4 asks to register it; margin +0.068 to +0.070 per fairness-4) a -0.04 loss eats more than half of it |
| P.1203 vs BBA (the self-declared weakest test, margin about +0.018, rp13risk-1) | none to down | 0 to -0.03 (E3: -0.0002 at p 0.01, -0.033 at p 0.03) | the planner entry lowers rungs everywhere; the trigger entry could only help if p_out separated false alarms from catches, but the trigger already reads the same `features6` context, so the only new input is the RTT precursor (+0.005 AUC) |
| mean SSIM non-inferiority vs BBA (0.05-0.09 dB headroom, rp13risk-4) | down | -0.01 to -0.3 Mb/s of bitrate, i.e. further into the headroom | E3 bitrate column |
| second seed, browser | unknown | - | not piloted; the hazard head was trained on simulator history, the same shift that hurt the trigger in RP9 |

## 5. Risk

1. The head's calibration under the browser's different history statistics (the R11 lesson: the trigger trained on smooth simulator progress produced ~90%
   false alarms in Chromium). A planner entry would turn the same shift into lower bitrate everywhere, not only in outage windows.
2. Spending the weakest margins (P.1203 vs BBA, mean SSIM vs BBA, QoE vs TTP-MPC) to buy margins that already pass.
3. Evidence is thin by nature: 18 windows carry all the avoidable stalls, so any simulator comparison of stall tests is decided by a few windows.
4. dev6 / devcheck are not in this checkout, so a second dev week for the choice of rho, gamma would be trainsel only.

## 6. Acceptance rule (AUDIT_PROMPT_R14.md section 4)

"A fix is accepted only if, on development data, it does not lose any primary test the current candidate wins and improves the weakest margins."
Not met and not testable: the gate failed on E1 (a) and E3 (c), so the 5-seed simulator comparison with the pool (`claim13.sim_target`, 360 tests per arm)
was not run and no lost/gained-test table exists. **r11c stays the candidate.** No LEDGER R14-* entry for a candidate; the rejection itself is the entry
(the coordinator commits).

## 7. If the owner wants the loss documented anyway (not recommended)

`python3 -I exp_outage_forecast.py --full` prints, from the measured 1.7 s per window per ML arm:

```
  E1 info (no simulator)                                           0.10 CPU-h
  E2 ceiling + E3 caution (40 windows x ~4.5 arms)                 0.09 CPU-h
  E4 bank (1500 train6 windows x 3 cheap behaviours)               0.44 CPU-h
  E4 grid (9 settings x 3 arms x 300 windows + base)               3.97 CPU-h
  E4 sim phase A (seed 0, 4 arms, rp9 3000 + trainsel 1000)        7.56 CPU-h
  E4 sim phase B (seeds 1-4 + pool, only if phase A passes)       32.56 CPU-h
  total through phase A: 12.1 CPU-h = 3.0 h wall at 4 workers; with phase B 44.7 CPU-h
  cd /home/user/fc-abr/abr_v2 && nohup setsid nice -n 19 python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_outage_forecast.py --run all --workers 4 --ignore-gate > /home/user/fc-abr-r14/pipeline/r14/results_outage_forecast/full.log 2>&1 &
```

(`--full` adds `--ignore-gate` to the printed line because the gate fails; without it every E4 stage refuses.) Resumable by window; do not launch while the RP13 coordinator needs the cores.
E4's pre-stated choices: H 8 s, rho 0.1, n_hz 2, gamma 0.5, clip [0.67, 1.5], grid rho {0.05, 0.1, 0.2} x gamma {0, 0.5, 1} on trainsel windows 0..299, choice rule
"lowest rebuffer among settings with QoE >= base - 0.01, else reject".

## 8. What would be worth doing instead (not tested here, for the coordinator)

- The avoidable stall mass is concentrated in the first requests of a session (`PARTB8_REPORT.md:329`: "Requests made in the first 15 s of a session lose that
  edge"; `RCABR9Config.cautious_start` exists and is 0 in `cand_r10b.json`): a start-of-session caution setting is a cheaper, already-implemented knob than a
  forecaster. Not run; it would be a spec change (`cand13` `set`), no new code.
- Register the stall tests with the knowledge that 20 windows decide them (E2): report the 2-window floor stalls separately (they cannot be influenced).

## 9. Dry run (command and output)

`cd /home/user/fc-abr/abr_v2 && python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_outage_forecast.py --dry --workers 1` (29 s the first time, 6 s when the 5 windows are cached;
5 development windows: the 5 stalliest RP9-week windows for the simulator stages, 5 + 5 windows for the trace smoke test, 3 train6 windows for the toy bank):

```
== DRY RUN: <= 5 development windows per stage ==
[dry 1/5] trace study (REAL code, 5+5 windows so numbers are noise): 245 train rows (3 events at 8 s), 245 test rows; logistic p mean 0.0147 (base rate 0.0000)
[dry 2/5] hazard bank from 3 train6 windows x 3 behaviours: 432 rows, input dim 32 (= features6ctx 28 + 4 RTT precursors), 12 collapse events at 8 s (3 s); TOY head p mean 0.0274 (a STUB: it only proves the code path)
[dry 3/5] attach_planner: RCABR10 -> RCABR10Outage; fetch_rule kept: True; trigger entry rule built: True; multiplier at p_out 0.001/0.01/0.05: [1.5, 1.0, 0.67]
[dry 4/5] simulator v5 (physics penalised, r13.play_one), r11c seed 0 on RP9-week windows [1941, 964, 1384, 653, 360], 7 arms (23 s):
  arm            sum_rebuf_s stalled_w      qoe_lin bitrate_mbps     abandons        p1203  d_qoe_vs_base
  base                  48.2         5       1.4443       7.0955       0.8000       2.6242        +0.0000
  plan                  35.0         2       0.7828       5.2829       0.4000       2.3975        -0.6615
  trig                  46.0         5       1.4222       6.9629       1.0000       2.6013        -0.0221
  both                  35.0         2       0.7828       5.2829       0.4000       2.3975        -0.6615
  orc_abandon           41.6         5       1.7453       6.9359       1.0000       2.6094        +0.3010
  orc_request           35.0         2       2.1849       6.9159       0.0000       2.7735        +0.7406
  floor                 35.0         2      -3.6951       0.2000       0.0000       1.6681        -5.1394
[dry 5/5] parity: our 'base' arm vs RP11's committed r11c seed-0 rows (p11_runs/t15_rp9), max |rebuffer_s diff| 0.00e+00
[dry] the gate for the FULL stage (not evaluated on 5 windows): (a) dAUC(RTT) at 8 s +0.0053 CI [-0.0027, 0.0129] -> FAIL; (b) ...; (c) ... -> FAIL
== dry run finished in 29 s ==
```

(The `plan`/`both` rows of the dry run are the toy head's pathological caution, they carry no evidence. The `base` row reproduces RP11's committed rows exactly.)

## 10. Reproduce

```
cd /home/user/fc-abr/abr_v2
nice -n 19 python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_outage_forecast.py --dry --workers 1
nice -n 19 python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_outage_forecast.py --run info                 # ~4 min, no simulator
nice -n 19 python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_outage_forecast.py --run ceiling --workers 2   # 20 windows
nice -n 19 python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_outage_forecast.py --run caution --workers 2   # 20 windows
python3 -B /home/user/fc-abr/pipeline/lock_r13.py check     # R13.lock OK
```
