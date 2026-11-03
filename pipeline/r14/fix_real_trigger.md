# R14 fix candidate: a trigger trained on REAL browser progress (same x1.5 threshold policy)

Author: research engineer, R14 audit (2026-11-03). Files: `pipeline/r14/fix_real_trigger.md` (this), `pipeline/r14/exp_real_trigger.py`
(experiment), `pipeline/r14/real_trigger14.py` (model code), `pipeline/r14/p14_specs/cand_r14rt.json` (candidate spec), results in
`pipeline/r14/results_real_trigger/`. Nothing in the main checkout was edited; `python pipeline/lock_r13.py check` prints `R13.lock OK`
after all runs (run from the main checkout, bytecode writing off).

## Verdict (read this first)

**Not viable. The candidate is rejected on development data; r11c stays.** On the 10,207 real downloads of the observe-only run, a trigger
fine-tuned on the real player's progress does not beat r11c's simulator-trained trigger at the same number of false alarms (cross-validated
by window): at equal false alarms it fires no later than the R10 rule on 35 of the 59 real stalls against r11c's 42 (window-bootstrap 95%
interval of the difference [-16, +1] downloads), and its per-check AUC for "abandoning now helps" is 0.938 against 0.940 for the old trigger
(0.913 against 0.929 in the first three seconds, where the real player's noise and an outage look alike). The fix therefore cannot improve
the metric it was meant to improve (P.1203 against BBA, rp13risk-1) without giving back stall catches. A pre-stated offline gate in the
script (`gate_status`) failed, so the hours-long simulator stage was not run; its plan, cost and command are below should the owner want the
loss documented. Findings addressed: **rp13risk-1** (primary), **rp13risk-4** (the browser's bitrate loss from false abandonments);
touches rp13risk-2 (the pilot data it needs is committed: `realplayer11/runs/r10b_obs*`).

## 1. The problem and what the record already says

rp13risk-1: P.1203 against BBA is the protocol's self-declared weakest test (`pipeline/PREREG_R13.md:25` "The expected weakest browser
test is P.1203 against BBA ... this registration accepts that risk rather than tune further."). The audit projects its browser margin to
about +0.018 (P(pass) 0.64) because the ML loses 0.063 P.1203 between physics v5 and Chromium (`pipeline/r14/audit_rp13risk.md` section 5.1:
`p1203 real 4.1900 | v4 4.2574 | v5 unit 4.2529`; -0.332 in the 8.6% of windows where real abandons exceed v5's), while BBA loses about 0.009.
The cause per the LEDGER (`pipeline/LEDGER.jsonl:389`): "refetch at rung 0 after an abandonment (deep dips), with 4x more abandonments in
the real player than in the simulator".

The candidate's rule is `abr_v2/src/abr/eval/abandon11.py` (`condition11`, line 47) at `thr_scale` 1.5 (`pipeline/p11_specs/cand_r11c.json:5`
`"thr_scale": 1.5`): it fires when the usefulness test holds and either the steady-rate test or the learned trigger (probability >
1.5 x the seed's threshold, 0.24/0.20/0.19/0.22/0.19 in `p10_specs/cand_r10b.json`) holds. The trigger is `p9_models/abandon9c_s{k}.pt`
(leakage-6 / planner-4: not `abandon10`), trained on simulator progress (smooth). R11 already knew its false alarms: 258 false alarms and 57
of 59 stalled downloads fired on (`r11_runs/obseval_r10b_obs.json`, variant `t1.5_p1_k1.0_s1.0`).

What R11 already tried (LEDGER:375, `R11-noise-trigger`): `abandon11_s*.pt`, a trigger retrained on the simulator bank with real *noise
ratios* multiplied onto the simulated progress, labels from the trace: "no better trade-off than R10's trigger ... In the first seconds of a
real download, an outage and the player's noise look alike". The candidate here is different in the two places that matter: features are the
real per-second progress itself (not simulated progress times a noise draw) and the "continue" outcome is the real logged one.

## 2. The change (new files only)

No locked file is touched; no new rule class is needed.

* `pipeline/r14/real_trigger14.py`
  * `build_dataset` (REAL): replays every session of `realplayer11/runs/r10b_obs` (observe-only: ML r10b's rule evaluated each second, never
    abandoning, so each download is seen to its end with its real outcome) through `control.MeasuredSession`, exactly as `pipeline/r11_trigeval.py`
    does, and records per progress check: `abandon9.progress_features2` of the real progress (47 inputs), the usefulness and steady tests, the
    old trigger's probability, the real stall the download caused (`fetch_s - buffer_before_s`), and the stall that abandoning at that second
    would have caused (stale bits drained, two round trips, rung-0 refetch on the window's trace, the same label construction as
    `abandonnet10/11`'s bank). Label "abandoning now helps" = real continue stall > abandon stall.
    Self-check: its R10 and r11c counts reproduce `r11_obseval` exactly (383 fires / 326 false alarms / 57 stalled; 315 / 258 / 57, 42 no
    later than R10; 0 rung mismatches).
  * `finetune` (REAL): StallNet-format MLP (128-128-1) warm-started from the seed's own `abandon9c_s{k}.pt`, L2-SP towards it, class-weighted
    BCE on the checks where the net is consulted (usefulness test true). The saved file has `abandon9c`'s exact format, so it loads through
    `abr.policy.stallnet.StallNet` unchanged (dry run: `max |diff| 0.00e+00` against the numpy `Head`).
  * `calibrate_base_thr` (the "same threshold policy"): the head's base threshold is set so that its trigger alone fires on as many
    training downloads as the old trigger at its own seed threshold x1.0; the rule then runs at base x1.5 with the steady test, persist 1,
    guard off, i.e. `cand_r11c.json`'s `abandon11` block unchanged.
  * `offline_eval`: 5-fold cross-validation, folds by window (`pos mod 5`), heads and base thresholds fitted on four folds and scored on the
    fifth with the head of the window's own ML seed (`i mod 5`); frontier over threshold multipliers 0.8..3.0 for head and old trigger.
  * `specs14` and `p14_specs/cand_r14rt.json`: the candidate as an R13-style spec (`{"base": "r11c", "set_seed": {...}}`: only
    `abandon_net` and `abandon_threshold` per seed change).
* How it plugs into the existing runners without code changes: `r11.build` (`pipeline/r11.py`, rule tuple `learned11`) and
  `realplayer13/control.make_abandon` (`realplayer13/control.py:89-92`, `Learned11(policy, StallNet(str(ROOT / spec["abandon_net"])), float(spec["abandon_threshold"]) * ts, ...)`)
  both read the net path and threshold from the spec, so the head runs in `r11.py`/`r13.py` (via `cand13.specs`) and in
  `realplayer13/pilot13.py --ml r11c --ml2 r14rt` (`pilot13.py:41`, `--ml2`, paired in the same windows) once `cand_r14rt.json` is copied to
  `pipeline/p13_specs/` in the implementation worktree (verified: `cand13.specs('r14rt')` with `SPECS` pointed at `p14_specs` returns the
  five seeds with `abandon_net=pipeline/r14/results_real_trigger/models/abandon14_s{k}.pt` and rule `['learned11', [1.5, 0.0, 0.5, inf, 1.0, 1.0, 1]]`).
  The browser needs no new control code for this fix.
* `pipeline/r14/exp_real_trigger.py`: `--dry`, `--full`, `--run offline|grid|spec|sim|score|all` (section 8).

What is stub and what is real: the dataset, the fine-tune, the cross-validation, the equal-footing comparison, the spec and the dry
simulator run are real and were run. Stub / not done: the simulator stages 2-3 over hundreds of windows (not run: the gate failed), any
browser pilot (needs 10 h of Chromium; not allowed here), a second architecture, and closed-loop labelled data (the closed-loop runs
`r10b_extra*`, `r11a/r11c_pilot` abandon, so their downloads' outcomes are censored; they are not used for labels, only listed as unlabelled
checks of the same windows).

## 3. Development-data evidence (what was actually run)

Data: `realplayer11/runs/r10b_obs` (RP9 week, burned and development data since `LEDGER.jsonl:369` R11-start; 275 windows = the 160
extra-abandon windows + 115 ordinary, `LEDGER.jsonl:372`). 270 sessions have progress checks; **26,028 checks, 10,207 downloads, 59 real stalls
(148.5 s)**; the label has **58 helpful downloads (568 helpful checks)** among them. No sealed data was read. Compute: the dataset replay took 3 minutes wall
(one core), each cross-validation 45-90 s wall (about 2.5 CPU-minutes), all at nice 19 from the worktree, no simulator window beyond the 5 of the dry run.

### 3.1 Cross-validated comparison on the real downloads (command: `python3 -I exp_real_trigger.py --run offline`, output `results_real_trigger/offline.json`)

First-order scoring as in `r11_obseval` (an abandonment would change what follows). "On time" = fires no later than the R10 rule (x1.0) on
a stalled download. "Averted" = sum over fired stalled downloads of (real continue stall - abandon stall at the fire second).

```
  rule                                   fires   false_alarms  stalled_fired  on_time  stall_s_averted
  R10 rule x1.0 (ref)                      383            326             57       57          142.5
  r11c rule = old trigger x1.5             315            258             57       42          142.4
  old trigger x1.25                        342            285             57       47          142.4
  old trigger x2.0                         262            205             57       32          142.0
  old trigger x3.0                         208            156             52       18          135.5
  REAL head (CV, default HP) x1.0          397            341             56       43          141.6
  REAL head (CV) x1.25                     278            223             55       33          140.1
  REAL head (CV) x1.5   (the policy)       180            133             47       15          123.9
  REAL head (CV) x2.0 = x3.0               158            118             40       12          112.8   (= the steady test alone)
  EQUAL FALSE ALARMS (<= 258): r11c 57 stalled fired, 42 on time, 142.42 s | real head x1.2: 299 fires, 244 FA, 55 stalled, 35 on time, 141.12 s
```

The old trigger's own frontier at the same footing (`frontier_old`): x1.6 = 299 fires / 242 FA / 57 stalled / **42** on time; x1.85 = 278 / 221 / 57 / 35.
So at ~243 false alarms the old trigger catches 2 more stalls and 7 more on time than the head. Paired by window, head(x1.2) minus r11c:
fires -16 [-46, +12], false alarms -14 [-43, +14], stalled on time **-7 [-16, +1]** (5000 window-bootstrap resamples, `results_real_trigger/extra_stats.txt`).
Per-check AUC on the "helpful" label (useful rows): old trigger 0.9402, head 0.9376; seconds 1-3 only (174 positives of 17,257 checks): 0.9293 vs 0.9128.

Why the policy as literally stated is awkward for the default head: positive-class weighting (20x, pre-stated `HP`) inflates probabilities
(calibrated base thresholds 0.62-0.71), so "x1.5" lands at p > 0.93-1.06 and the trigger almost never fires (180 fires, 26 trigger-only).
The equal-false-alarm rows are scale-free and carry the verdict; the `pos1` variant below has an interpretable scale.

### 3.2 Pre-stated head variants (command `--run grid`, `results_real_trigger/offline_grid.json`; selected on the same CV, so optimistic for the head)

| variant | hyper-parameters (vs default l2sp 3e-3, pos_weight 20, 12 epochs, lr 3e-4) | x1.5: fires / FA / stalled / on time | equal-FA point: FA, stalled, on time, s averted |
|---|---|---|---|
| default | - | 180 / 133 / 47 / 15 | x1.2: 244, 55, 35, 141.1 |
| l2sp3e-4 | l2sp 3e-4 | 183 / 136 / 47 / 18 | x1.2: 249, 55, 35, 140.1 |
| l2sp3e-2 | l2sp 3e-2 | 165 / 121 / 44 / 12 | x1.15: 254, 57, 37, 142.1 |
| pos5 | pos_weight 5 | 306 / 251 / 55 / 38 | x1.5: 251, 55, 38, 141.1 |
| pos1 | pos_weight 1 (calibrated) | 327 / 271 / 56 / 42 | x1.6: 252, 56, 40, 141.4 |
| ep30_lr1e-3 | 30 epochs, lr 1e-3 | 341 / 289 / 52 / 34 | x1.7: 254, 52, 33, 132.2 |

r11c: 315 / 258 / 57 / 42, 142.4 s. No variant reaches r11c's on-time count at equal false alarms (best: pos1, 40 vs 42, within noise of equal).
Not tuned further: the information is not in the progress, as R11 concluded (`LEDGER.jsonl:375`); 59 stalls cannot support more capacity.

### 3.3 Where the false alarms come from (why the ceiling is low)

Of r11c's 258 false alarms, **the steady-rate test alone produces 118** (steady-only rule: 158 fires, 118 false alarms, 40 stalled fired, 12 on
time; this is also where the head's curve saturates at x2-x3). A trigger replacement cannot touch them. So even a perfect trigger removes at
most 140 of 258 (54%) and, by construction, 17 of the 57 stalled downloads r11c catches are caught by the trigger only. (Computed from the
dataset: `real_trigger14.fire_second` with a threshold of 9.0.) Of r11c's false alarms 105 coincide with a true steady test at the fire second.
False alarms fire at seconds 2-4 (82/84/55 of 258), stalled catches at second 2 (25 of 57): the same seconds.

### 3.4 Simulator v5 stage (planned, not run: gate failed)

Pre-stated gate (`gate_status`, written before the first CV): at the equal-false-alarm point the head must fire on time on at least as many
stalled downloads as r11c AND avert at least 98% of its stall seconds. Result: **FAILED** (35 vs 42; 141.12 vs 142.42 s). `--run sim` refuses
to run unless `--ignore-gate`. Plan if the owner wants it documented: r11c vs `r14rt` (5 seeds each) and the R13 pool (Fugu, BBA, MPC,
RobustMPC, BOLA, Pensieve-Puffer) under physics v5 via `r13.play_one`, on `rp9` **minus the 275 training windows** (2,725), `trainsel`
(1,000), and `dev6`/`devcheck` (1,500 each) where their window files exist; scored with `claim13.sim_target` (360 tests per arm), reporting
tests lost/gained, the weakest margins, P.1203 and mean SSIM against BBA. **Environment fact:** `datasets/puffer/windows6_dev6.npz` and the
devcheck window file are absent from this checkout (`FileNotFoundError` on the first attempt), so only `rp9` and `trainsel` can be played
here; the script detects this (`available_splits`). Cost, measured by the dry run: 0.61 s per window per arm, 16 arms, 3,725 windows =
10 CPU-hours, 2.5 h wall at 4 workers (`--full` output below).

## 4. Dry run (command and output)

`cd /home/user/fc-abr/abr_v2 && python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_real_trigger.py --dry`, 49 s. The four rp9 windows are the
first non-observed windows where RP11's committed r11c rows abandon (a calm window would show nothing), plus `trainsel` 0. **5 windows is a
plumbing check, not evidence**: it shows the head loads in the existing builders and the simulator, and that our r11c arm reproduces RP11's
committed rows exactly.

```
== DRY RUN: <= 5 development windows ==
[dry 1/4] data smoke: 5 observed RP9-week sessions -> 634 real progress checks, 479 where the net is consulted, 33 in downloads that stalled, rung mismatches vs the replay 0
[dry 2/4] heads: FULL (stage 1), base thresholds [0.66088, 0.70887, 0.65241, 0.68164, 0.61806] (old trigger (0.24, 0.2, 0.19, 0.22, 0.19))
[dry 3/4] StallNet(abandon14_s0.pt) == Head: max |diff| 0.00e+00; head p mean 0.0717 vs old trigger p mean 0.0081
[dry] windows: [('rp9', 6), ('rp9', 9), ('rp9', 16), ('rp9', 27), ('trainsel', 0)] (rp9 ones: the first non-observed windows where RP11's committed r11c rows abandon)
[dry 4/4] simulator v5, 5 windows x 12 arms (60 sessions) in 47 s wall (policy construction per call included); simulation alone 0.61 s per window per arm
  arm                 qoe_lin   rebuffer_s      stalled bitrate_mbps        p1203     abandons
  r11c                 8.5986       0.0865       0.0400       9.8935       3.6218       1.7600
  r14rt                8.6949       0.0865       0.0400       9.9146       3.6613       1.5600
  bba                  5.5753       1.8044       0.4000       9.2694       3.4509       5.2000
  robustmpc            6.9645       0.0000       0.0000       7.6363       3.3654       1.6000
  parity: our r11c arm vs p11_runs/t15_rp9 (RP11's committed r11c rows) on 4 RP9-week windows x 5 seeds: max |qoe_lin diff| 0.00e+00
== dry run finished in 49 s ==
```

(Five windows: the head abandons 0.2 times less per session and QoE is +0.10 with identical stalls. This is anecdotal; the simulator's
smooth progress is not the distribution the head was trained on, and nothing here changes the verdict.)

`--full` output (the exact detached command):

```
estimated cost of the full experiment (stage 2 dominates; stage 1 is minutes, stage 3 is a bootstrap):
{"arms": 16, "windows": 3725, "sec_per_window_per_arm": 0.605, "cpu_hours": 10.02, "wall_hours_at_4_workers": 2.5}
detached launch (resumable: rerun the same line after a crash or container restart):
  cd /home/user/fc-abr/abr_v2 && WORKERS=4 nohup setsid python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_real_trigger.py --run all --workers 4 > /home/user/fc-abr-r14/pipeline/r14/results_real_trigger/full.log 2>&1 &
offline gate (stage 1 result, pre-stated): FAILED - head x1.2: on-time 35 vs r11c 42, averted 141.12 vs 142.42 at <= 258 false alarms
  stage 2 refuses to run while the gate is failed. To run it anyway (document the loss in the simulator), add --ignore-gate to the command above.
development splits on this machine: ('trainsel', 'rp9') (dev6/devcheck window files are absent from this checkout; ...)
```

## 5. Expected effect on each primary test if the candidate were adopted (direction and rough size)

Reasoning from the offline numbers; none of these was measured in the simulator or the browser.

| primary test family | direction | rough size | reasoning |
|---|---|---|---|
| P.1203 vs BBA (rp13risk-1, the target) | up, negligible | about +0.003 against a gap of 0.03-0.05 | equal-FA head removes 14 of 258 false alarms (-5%, interval [-43, +14]); if the browser's -0.063 P.1203 loss scales with false abandonments (the LEDGER's stated cause; proportionality not verified) the recovery is 0.05 x 0.063. Even a perfect trigger recovers at most 54% x 0.063 = 0.034 (section 3.3), and could not do so without losing the 17 trigger-only stall catches |
| mean SSIM vs BBA NI, bitrate (rp13risk-4) | up, negligible | << 0.01 dB | same 5% of false abandonments; the 0.2 dB margin headroom (0.05-0.09 dB) is not changed by this |
| linear QoE vs MPC/RobustMPC/BOLA/Fugu/BBA | up, negligible | about +0.002 per window | r11a pilot: -0.95 abandons per session bought +0.43-0.46 QoE on hard windows (`LEDGER.jsonl:374`), i.e. ~0.45 per avoided false abandonment; 14 fewer over a sample whose windows are mostly hard windows (8% of the week) |
| stall tests vs RobustMPC / BOLA (the thin ones) | flat to worse | stall seconds averted -0.9% (141.1 vs 142.4 s); on-time catches -7 of 42 (interval [-16, +1]) | catches that come late turn a long stall into shorter, more frequent ones (r11a: 4.1% vs 2.05% stalled sessions, `LEDGER.jsonl:374`), which is exactly the stall-frequency family whose browser P(pass) is ~0.8 (`audit_rp13risk.md` 5.3) |
| SSIM-QoE / Fugu tests | no change | - | not on the trigger's path |

Net: the only test it could help is the one it cannot help enough, and it risks the stall family that is already the second weakest.

## 6. Risks (had it been viable)

1. **Tiny supervision.** 59 stalls, 58 helpful downloads, hard-biased windows (160 of 275 were selected because the ML abandoned more in the
   real player than in the simulator, `LEDGER.jsonl:372`). The within-sample comparison is paired and fair, but absolute counts are not
   population rates (the stalled share is 0.58% of downloads here).
2. **Optimistic CV for the head.** Folds are by window; windows cut from one Puffer recording can sit in different folds (not checked against
   `common.recording_of`), which can only favour the head. The verdict is therefore conservative for the head.
3. **Counterfactual labels** use the window's trace (the R10/R11 convention; real/trace totals match, median 1.02) and the first-order scoring
   ignores that an abandonment changes the rest of the session.
4. **Distribution shift into the simulator.** The head sees smooth simulated progress in `r11.py`/`r13.py` (it fires less there: 1.56 vs 1.76
   abandons in the dry run), so the simulator's v5 stall tests would move for a reason that is not the browser's.
5. **Training windows are RP9-week windows**, so any evaluation on `rp9` must exclude them (done: 2,725 windows) and a browser pilot must use
   windows outside `obs_windows.json` (or a cross-fitted pilot, five fold-specific heads, which `pilot13.py` cannot do: a `realplayer14/pilot14.py`
   with a per-window candidate name would be needed).
6. **Environment:** dev6/devcheck window files missing here (section 3.4); dataset replay needs `realplayer11/runs/r10b_obs_checks` (committed).

## 7. Acceptance rule (AUDIT_PROMPT_R14.md section 4) applied

"A fix is accepted only if, on development data, it does not lose any primary test the current candidate wins and improves the weakest
margins." The offline evidence shows no improvement of the weakest margins (P.1203 vs BBA recovers about +0.003 of a needed 0.03-0.05; stall
catches fall) and a possible loss in the stall family, so the rule is not met; the simulator stage that would test "no primary test lost" was
not run because it cannot rescue the first condition. **Decision: rejected; r11c stays the candidate.** What would be needed instead
(not this fix): the 118 steady-test false alarms and the rung-0 refetch are the larger share of the browser loss (rp13risk-1's second lever,
"refetch above rung 0 conditioned on the outage forecast"); r13a's graded refetch did not help in the browser (`LEDGER.jsonl:391` per the audit),
so a lever is still open there, which this experiment does not test. The reusable by-product is the labelled dataset
(`results_real_trigger/dataset_r10b_obs.npz`, 26,028 real checks) and the equal-false-alarm scoring, which any alternative rule can use on
the real downloads in minutes.

## 8. How to rerun

```
cd /home/user/fc-abr/abr_v2
python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_real_trigger.py --dry          # <= 5 dev windows, ~50 s
python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_real_trigger.py --full         # estimate + the detached command
nice -n 19 python3 -I .../exp_real_trigger.py --run offline    # dataset (3 min, cached) + CV (45 s) + final heads; prints the gate
nice -n 19 python3 -I .../exp_real_trigger.py --run grid       # the variants of 3.2 (cached per variant)
python3 -I .../exp_real_trigger.py --run spec                  # p14_specs/cand_r14rt.json
python3 -I .../exp_real_trigger.py --run sim --ignore-gate     # simulator v5 (resumable by window; hours)
python3 -I .../exp_real_trigger.py --run score                 # claim13.sim_target for r11c and r14rt, lost/gained tests
```

Conditional browser pilot (only if a future variant passes the offline gate and the simulator stage): copy `p14_specs/cand_r14rt.json` to
`pipeline/p13_specs/`, then `cd abr_v2 && python ../realplayer13/pilot13.py --windows <json of non-observed hard windows> --tag r14rt_pilot --ml r11c --ml2 r14rt
--slots robustmpc,bba,bola --lanes 8` (paired r11c vs head in the same windows; ~241 windows x 5 slots is ~10 h on one 8-lane machine by the
planner-3 estimate); analysis fixed before the run: paired clustered bootstrap of QoE, P.1203, stalled share and false alarms per arm from
the harness checklog; accept only if browser ML-minus-BBA P.1203 shift is within 0.02 of BBA's and no v5 stall test is lost.

Limits of this document: all counts are from the committed observe-only run; nothing in the browser or in the simulator beyond 5 windows was run
for this fix; "not verified": the proportionality of the P.1203 loss to false abandonments, window-to-recording independence of the CV folds.
