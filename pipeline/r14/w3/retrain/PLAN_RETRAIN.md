# PLAN_RETRAIN: retraining r11c's four networks for the real media (ladder14)

Status: recon only (R14 W3, development). Nothing was trained and no committed model was touched. Everything below was read from
the code at /home/user/fc-abr (main worktree, same remote lFalcoNl/fc-abr-ml) and the numbers marked "measured" come from
micro-benchmarks run here on one core with `ladder14.install()` active, windows of rp9 (script in the session scratchpad, not committed).
Paths are relative to the repo root. Anything marked "estimate" or "not recorded" is that.

## 0. What r11c uses and the one thing that makes retraining cheap

r11c = `pipeline/cand13.py:21-25` (`_r11c`) -> `pipeline/p11_specs/cand_r11c.json` (abandon11 knobs, thr_scale 1.5) -> base
`pipeline/p10_specs/cand_r10b.json` (5 seeds). Per seed k = 0..4:

| role | file | class that loads it |
|---|---|---|
| capacity quantile forecaster | `pipeline/p8_models/rc8_g8c_s{k}.pt` | `abr.training.capacity6` / `abr.policy.rcabr6` |
| transmission-time predictor | `pipeline/p8_models/ttp8_parity_s{5+k}.npz` (s5..s9, mixed at ttp_mix 0.75) | `abr.policy.ttp_mpc.TTPNet` |
| next-download stall classifier | `pipeline/p10_models/stall10_s{k}.pt` | `abr.policy.stallnet.StallNet` |
| abandonment trigger | `pipeline/p9_models/abandon9c_s{k}.pt`, path built in `pipeline/r9.py:199`, `specs13.py:83` | `StallNet` |

All four generators build their policies and simulator state from `Config().ladder` / `p4.sim_config`, never from a literal ladder.
`ladder14.install()` replaces `Config.__init__` so that default `Config().ladder` is the real media, and wraps `simulator.player_step`
for the 12 s / 30 s buffer targets (`pipeline/r14/w3/ladder14/ladder14.py:123-148`). So calling `install()` once at the top of a
generator process (before any policy is built; ProcessPool workers inherit it by fork on Python 3.13, on 3.14 force
`multiprocessing.set_start_method("fork")`) makes every bank play the new media. Measured: forecast8 `_bank_part`, ttp8 `_gen`,
stallnet10 `_bank` and abandonnet9 `_bank` all run unchanged under `install()` (with `LADDER14_BASE=<clone>`, since ladder14.BASE defaults
to /home/user/fc-abr-fable, `ladder14.py:48`).

What does NOT work unchanged: (a) every generator hard-codes `puffer6.load("train6", ...)` (forecast8.py:73, ttp8_train.py:90,
stallnet8.py:53, stallnet10.py:73, abandonnet9.py:71); (b) every script writes to its old output directory and would OVERWRITE the
committed r11c nets (forecast8.py:32 MODELS, ttp8_train.py:46 OUT, stallnet10.py:36-40 MODELS/BANK/TRIGGER, abandonnet9.py:38,41
MODELS/ON_POLICY, which also names the old net paths); (c) the stages are not shardable across machines as written (forecast8 builds one
bank file in one ProcessPool; ttp8 caches one example dir). A ~150-line driver `pipeline/r14/w3/retrain/retrain14.py` fixes all three
without editing any existing file (it imports the modules, calls `install()`, rebinds `puffer6.load`, `MODELS`, `OUT`, `BANK`, `TRIGGER`,
`ON_POLICY`, and exposes `bank <family> --lo --hi`, `train <family> --seed`). That driver is the only new code; see section 6.

## 1. Per-net findings

### 1.1 Forecaster rc8_g8c_s{0..4}.pt (capacity6 quantile MLP)
1. Script/command: `cd abr_v2 && python ../pipeline/forecast8.py g8c` (forecast8.py docstring line 4-5), cycle file `pipeline/p8_cycles/g8c.json`
   (hidden 256, epochs 16, bank_max 4,000,000, 12 horizons grid 1..48 s, bank_ranges [0,8000)+[10000,30000), features "f6ctx", one DAgger
   round on [0,8000) with planner "dp" horizon 12, persistence 0.9, risk_tau 0.1, stall_weight 32, train_workers 2). Writes `rc8_g8c_s*.pt`
   and `rc8_g8c.json`; the final nets are the DAgger-round nets (round-1 nets are `rc8_g8cr1_s*.pt`). Provenance in LEDGER: `P8-B-featval`
   (features6 + session context, pinball 0.0472 vs 0.0484), `P8-B-B14/B15` (g8c adopted).
2. Data: train6 positions 0..7999 + 10000..29999 (28,000 windows; 8000..9999 is TRAIN-select, forbidden, forecast8.py:96), Puffer 2022-01-01..14. Samples:
   five behaviour policies play each window under rule A1 (`rollout_a1`, forecast8.py:46-59): TTP-MPC (net `ttp8_fugu_s0.npz`, old ladder), mpc8,
   bola (6 s target), robustmpc8, uniform random. At each consulted decision the row is `features6(..., context=True)` (28 floats) and the
   label is the next 64 s of the window's true capacity divided by the level (`fut`). Round 2 adds the DAgger bank (seed-0 round-1 net inside
   RC-ABR 6) on 8000 windows. Random 4M-row subsample (forecast8.py:112-113), 10% of windows held out, loss = pinball over 15 taus x 12 horizons.
3. Ladder/segment dependence: yes, through the inputs. `features6` (rcabr6.py) contains log segment size in Mbit of the last 8 downloads
   (`lsize*`), goodputs relative to the level, log level, RTT. New media: sizes ~0.29x (2 s x <=5.9 Mb/s vs 4.004 s x <=16 Mb/s), the RTT share of a
   download is twice as large, 100 decisions per window instead of 49. DIAG.md (round1/diag, section "Input distribution"): 33.6% of fc rows have
   some |z|>3 vs 17.6% on the old media for the same windows and policy (lsize5/6 mean z -0.6 vs +0.4; q10 -0.86). The behaviours' rung choices (hence sizes) change
   with the ladder, so the bank must be regenerated, not rescaled.
4. Cost: recorded `rc8_g8c.json` "seconds": 2933 s for the whole run (bank of round 1 may already have existed: build_bank returns early if the file exists,
   so this is a lower bound; wall clock on unknown cores). Measured now, one core, new ladder: bank 0.83 s/window (all 5 behaviours), DAgger bank
   1.15 s/window, training 17 s per epoch per 1M rows (256-256 MLP, batch 1024). At 100 decisions x 5 behaviours = 500 rows/window.
5. Change to retrain: `install()`; point loads at the new window set; new MODELS dir; no hyper-parameter change needed. `fut` indexes the window's capacity with
   `idx % n` (REAL_TIME_PLAYBACK), independent of the ladder.

### 1.2 TTP ttp8_parity_s5..s9.npz
1. Script/command: `cd abr_v2 && python ../pipeline/ttp8_train.py parity --sets 5,6,7,8,9` (docstring line 4; `--sets` default 0..4; file
   `pipeline/p8_models/ttp8_parity.json` lists sets 0..9; s0..s4 are the TTP-MPC comparator's, s5..s9 are the ML's, per PREREG8C.md:47-49 table
   which pairs rc8_g8c_s0 with ttp8_parity_s5, etc.). The exact invocation that made s5..s9 is not written anywhere I could find (grep of
   *.md/*.sh/*.py/LEDGER finds only the default); the set index = seed trains with seed 100 k + step (ttp8_train.py:145 via fugu_train.train_step).
2. Data: recipe "parity" = train6 positions 0..7999 + 10000..27199 train, 27200..29999 validation (ttp8_train.py:50-52). Samples: behaviours = tuned MPC h5,
   BBA-0, uniform random (`Recorder`, lines 54-74, `_gen` 77-106), physics v4 + rule A1; for each consulted decision d and each step i = 1..8 the
   example is (history features of decision d, log size of the rung requested at decision d+i-1) with label = 0.5 s bin of that download's whole fetch time
   (abandoned time included, `bin_of`). 21 bins; one 64-64 MLP per step i; cross-entropy; Adam 1e-3, batch 1024, <=40 epochs, early stop patience 3
   (`analysis_nistall/fugu_train.py:103-142`). Mean/sd and `tail_s` (mean time of the open >=10 s bin) are computed on the training examples and saved in the npz.
3. Ladder dependence: strong. Inputs are `history_features` (abr/policy/ttp_mpc.py:47-60): log goodput, log size (Mbit), size/throughput per past chunk, RTTs, plus the candidate's log size.
   The labels are download times of the new segment sizes (2 s segments: bins 0.5 s now cover a whole segment in 1-2 bins; top rung 5.9 Mb/s x 2 s = 1.5 MB). DIAG.md: 18.8% of ttp rows have some |z|>3 vs 9.3% old.
4. Cost: not recorded (the json "train_n"/"val_n" fields are index sums, a documented reporting bug). Measured now: example generation 0.15 s/window (3 behaviours,
   ~2400 examples/window); `train_step` on 1M random-label rows took 103 s (4-5 epochs before early stop); real labels will need more epochs, estimate 3-6 min per 1M rows per step.
5. Change to retrain: `install()` + window source + `OUT`; example generation is already per-position and parallel. Recommended reduction: train on positions 0..7999 only (9 000 windows with 1000 for validation;
   ~2.4M examples per step, estimate ~15-20 min per step, ~2-2.7 h per set) instead of 27,200 windows (3.4x more, ~7 h per set, estimate). The `fugu` recipe nets used as behaviour (ttp8_fugu_s0 in the forecaster bank, ttp4_s0 in the stall bank) are old-ladder nets;
   they only add behaviour diversity (labels are exact counterfactuals), keep them for the first pass.

### 1.3 Stall classifier stall10_s{0..4}.pt
1. Script/command: `cd abr_v2 && python ../pipeline/stallnet10.py bank --workers 4; python ../pipeline/stallnet10.py train --seeds 0,1,2,3,4; ... eval` (docstring lines 3-5; LEDGER `R10-stall10`: "stall9's windows, behaviours, inputs and network, labels under physics v5 (fill 0.5) and the ML's drain-aware rule (learned10, seed 0's trigger abandon9c_s0, threshold 0.24); 5 seeds (2000+k), 8 epochs").
   Lineage: stallnet8.py (recipe) -> stallnet9.py (28,000 windows, `rc9_pipeline.sh` lines 14-16) -> stallnet10.py.
2. Data: train6 positions 0..7999 + 10000..29999 (stallnet10.py:38), behaviours `stallnet8.BEHAVIOURS` (mpc8 h3, bola 6 s, ttp_mpc8 with `pipeline/p4_models/ttp4_s0.npz`, random; stallnet8.py:37-39), every download charged
   physics v5 (`physics5.penalized`, fill 0.5). At every playing decision it records the 32-float input for all 8 rungs and the label "fetching rung r next stalls" obtained by replaying the next download from an exact state copy with the ML's drain-aware rule `fetch_learned10` using trigger `abandon9c_s0.pt` at threshold 0.24 (stallnet10.py:40, 91-93).
   128-128 MLP, BCE, Adam 1e-3, batch 4096, 8 epochs, torch seed 2000+k, trained on p % 10 != 0, evaluated on p % 10 == 0. Held-out AUC 0.9874 s0 (LEDGER R10-stall10).
3. Ladder dependence: `abr.policy.stallnet.stall_inputs` (stallnet.py:19-34): `features6` with context (same OOD story as 1.1), start buffer = min(buffer, buffer_cap_s - segment_duration_s)/10, log(next size / (level x segment_s)) (so the 2x shorter segment is partly normalised out), rung/(n_rungs-1) (8 rungs both). `stallnet9.N_RUNGS = 8` is hard-coded (stallnet9.py:37): equal to the new ladder, so no change. DIAG d32: 31.6% rows with |z|>3 vs 18.1%. With install() the start-buffer feature saturates at (12-2)/10 = 1.0 because the planner is told cap 12 (ladder14 open item); the true buffer reaches 30 s at the top rung but the feature cannot see it (clipped), consistent in training and eval.
4. Cost: not recorded. Measured: 1.17 s/window (4 behaviours x ~100 decisions x 8 rung counterfactuals); training 3.0 s per epoch per 1M rows (rows = decisions x 8).
5. Change to retrain: `install()`, window source, `MODELS/BANK`, and make `TRIGGER` configurable (env/driver). Circular dependency: the label uses an abandonment trigger, which itself is trained on a bank played by a planner that uses the stall net. First pass: keep the OLD `abandon9c_s0` as label-time trigger (its features are mostly relative to the level, DIAG says d47 is 49% OOD, so this is an approximation, stated as such); optional second pass after section 1.4 with the new trigger.

### 1.4 Abandonment trigger abandon9c_s{0..4}.pt
1. Script/command (3-step chain, all `cd abr_v2 && python ../pipeline/abandonnet9.py ...`, docstring lines 3-11): (a) `bank --tag b` + `train --tag b` -> `abandon9b_s*.pt` (progress_features2, fb_p0 planner, rule A1, all 28,000 TRAIN windows outside TRAIN-select);
   (b) `bank --tag c` + `train --tag c` -> `abandon9c_s*.pt`: window p played by `cand_r9c.json` seed p % 5 with its own rule `learned:0.2,5,0` and trigger abandon9b (ON_POLICY, line 41); labels "continuing this download stalls" exact counterfactuals at each whole second of every playing download above the lowest rung;
   (c) `eval` for per-check AUC and per-download catch/false-alarm tables. LEDGER `R9-r9d-rule` (plan) and `R9-r9d-trigger` (result: per-check AUC 0.953-0.955). 128-128 MLP, BCE, 8 epochs, torch seed 3000+k, `p % 10 == 0` held out (abandonnet9.py:155-170).
   The per-seed thresholds in cand_r10b.json (0.24, 0.20, 0.19, 0.22, 0.19) were chosen by matching the held-out false-alarm rate (R9-r9d-trigger "verdict"), and r11c scales them by 1.5; T1 (claude/r14-t1) is recalibrating the knobs on real-browser logs, so retraining must output the new nets and the held-out threshold table but leave the final thresholds to that calibration.
2. Data: as above; `fb_p0.json` (stall_price 0, so its stall nets are unused; uses rc8_g8c + ttp8_parity) for tag b; `cand_r9c.json` (rc8_g8c + ttp s5..s9 + stall9 + prices 287/1/211/131/1) for tag c.
3. Ladder dependence: `abr.eval.abandon9.progress_features2` (abandon9.py:178-217): k/10, buffers/10, log(size/(level x seg_s)), rung/(n_rungs-1), delivered share, log rates relative to the level, the first 6 per-second rates, projected stalls, then features6 context. The 1-s check grid (`abandon.fetch_a1` MIN_ELAPSED_S = 1.0) means a 2-s segment gets 0-2 checks, so rows are far fewer per download than on 4.004-s segments and only slow-link downloads yield rows (fast link: download < 1 s: no check). DIAG d47: 48.9% of rows with |z|>3 vs 27.9% old (n=540 new rows only!).
4. Cost: not recorded. Measured: bank b-style 1.18 s/window, bank c-style 1.26 s/window; training is small (rows exist only for slow downloads) -> estimate 5-10 min per seed.
5. Change to retrain: `install()`, window source, MODELS, `ON_POLICY` spec and net paths -> new cand14c spec built from the NEW rc/ttp/stall nets (stall prices: take r10b's per-seed prices as a stand-in, they are flat from 1 to 100 per LEDGER R10-r10b / calfit_r10b.json; recalibration is a separate eval step). Must run last in the chain.

## 2. Windows: what exists, what is allowed, leakage

On disk now (`/home/user/fc-abr/datasets/puffer`, same in fc-abr-ml): `windows4_dev.npz` (3000, 2022-03), `windows4_test.npz` (3000, 2022-06), `windows6_rp9.npz` (3000, 2024-07-01..07), `windows6_rp13.npz` (6000, 2023-12-01..07; untracked: .gitignore:186 ignores datasets/puffer/ and only windows4_dev/test, windows4_train.json, windows6_rp9 are tracked via `git ls-files`), `windows4_train.json` (metadata only). NOT on disk: `windows6_train6.npz` (the training windows of every r11c net) and `windows4_train.npz`.

Median-capacity profile (measured): share of windows with median capacity < 6 Mb/s: windows4_dev 12.4%, windows4_test 6.1%, rp9 4.2%, rp13 3.9%. With the new top rung at 5.9 Mb/s, the learning signal is in the slow tail, so dev-train even positions give only 63 (rp9) + 130 (rp13) windows below 6 Mb/s and 127 + 282 below 12 Mb/s.

Option A (recommended): build train6. `cd abr_v2 && python ../pipeline/puffer6.py build train6` (puffer6.py:35 `OPEN` allows it; days = `puffer.SPLITS3["train"]` = 2022-01-01..14; keeps the first 30,000 windows in hash order; streams from
https://storage.googleapis.com/puffer-data-release, reachable from here: HEAD returned 200). It is the original training split, so positions 0..7999 and 10000..29999 are exactly r11c's training windows, 8000..9999 stay TRAIN-select (prices/thresholds), and there is no overlap
with any burned week (rp9 2024-07, rp13 2023-12, confirm/test 2023-2024) or with recordings of the dev-test windows. Time: RP13 (7 days, 468,736 windows seen) took ~20 min here (task statement); train6 is 14 days, estimate ~40-45 min, ~5 GB RAM (puffer6.build_train4 docstring: "in about 5 GB"). Output ~43 MB (rp13: 8.6 MB for 6000 -> 30,000 windows ~43 MB), under GitHub's 100 MB limit, so commit it once (git add -f) and every runner gets it by git pull. Also add the RP13 cache (8.6 MB, `git add -f`) since runners need it for evaluation.
The task text said train6 build "needs the TRAIN windows"; it also needs one extra hour of wall clock once, no other cost.

Option B (fallback, dev-train only): even positions of rp9 (1500) + RP13 (3000) = 4500 windows (about 10% of 28,000 windows and thin in the hard tail, see above). Needs the same driver (a `puffer6.load` rebinding mapping "train6" positions to this list), no network, no extra build. Leakage (measured, `common.recording_of`, pipeline/common.py:94-95): 365 of 1500 odd rp9 windows (24%) and 1288 of 3000 odd RP13 windows (43%) belong to a recording that also has an even-position window. Training on all even windows therefore trains on sessions that the odd evaluation windows sample too. Fix if Option B is used: train only on even windows whose recording has no odd window (1138 rp9 + 1698 RP13 = 2836 windows), or equivalently split by `hash(recording_of(name)) % 2`. Option A has no such issue against rp9/RP13 evaluation.
Also usable as extra dev-train (not recommended unless needed, it was PREREG4's dev/test): `windows4_dev` (3000, hardest: 12.4% < 6 Mb/s), tracked in git.

Within train6 the original held-out rule (`p % 10 == 0`) also splits windows of one recording across train and validation (a mild optimism in validation numbers, same as r11c; keep for comparability).

## 3. Priority: which nets first

Evidence (DIAG.md, 100 even pilot windows, real media): the ML plays the top rung in 99.9% of fast-link playing decisions, same as BOLA; its deficit vs BOLA's nominal bitrate (-72 kb/s) comes from startup fill (-108, not decided by any net) and is +33 on slow links. So retraining cannot move fast-link QoE; its effect is bounded to the ~8% slow-link decisions (and 4-12% of windows) and to rebuffer/VMAF there, plus the 12-s -> 30-s buffer dynamics. Of the ML-below-top decisions, 79% are blocked by the planner's own `stall_weight` (dp), 14% by the chance constraint, 6% by the stall price, so the forecaster (chance constraint and QoE expectation) and the TTP (mixed at 0.75 into the download-time distribution that feeds the stall term) drive them; the stall net only multiplies a price by a median probability 0.0055.
I have no measurement that links any of these nets to Yin QoE/VMAF; this ordering is expected effect from DIAG, not an ablation. A cheap check before committing all CPU: swap one retrained family at a time into the evaluation (4 swaps x ~15-25 min per 100-window dev sample, as in round1), since the retrained forecaster and TTP are the only ones whose bank does not depend on another new net.

Order: (1) forecaster + TTP together (stage 1, independent of each other); (2) stall10 (needs only old behaviours; can run in parallel with 1 at no dependency cost, but its payoff is smaller; training it is cheap); (3) abandonment last (depends on 1+2, its thresholds depend on T1's real-link recalibration, and DIAG d47 is based on only 540 new-media rows).

## 4. Training variants (aimed at VMAF and stalls)

All share the same banks (generated once, by variant V1); variants differ only in training-time weights, so each costs training CPU only. Hypotheses, not claims.

| id | what | aim | extra CPU-h | code change |
|---|---|---|---|---|
| V1 base | exact g8c / parity / stall10 / abandon9c recipes on train6 + ladder14 | reference, faithful | (main pipeline, section 5) | driver only |
| V2 hard-weighted | windows with median capacity < 12 Mb/s repeated 3x in forecaster, stall and trigger training (applied before the 4M cap); TTP unchanged | stalls and VMAF where the nets matter (slow tail) | ~5 (F 3, S 1.5, A 0.3) | weight/duplicate hook in driver |
| V3 stall-protect | forecaster pinball weight 2 on taus <= 0.1 (lower tail), stall net BCE pos_weight 4 | fewer stalls | ~4.5 (F 3, S 1.5) | 3-line copy of `capacity6.pinball` (weights vector) and `pos_weight` in the driver's train loop |
| V4 VMAF-leaning | forecaster pinball weight 2 on taus 0.3..0.7 (median band), nothing on the stall net | less conservative forecasts, higher VMAF at the same stall budget | 3 (forecaster only) | same hook |
| V5 combined | V2 data + V3 weights | best-guess stall+VMAF compromise | ~5 | same |
Per-variant finish: price/threshold recalibration is an evaluation step (`r10.py calfit`, section 5 stage E) and not CPU-heavy for training. Planner-level levers that need no retraining and probably matter for VMAF (planner QoE uses bitrate in Mb/s as its quality term, rcabr9 `q = bitrates/1000`; stall_weight 24; planning horizon 12 segments = 24 s now vs 48 s before) should be tried at evaluation time, not here.

## 5. Concrete commands, CPU-hours, stage graph

Position sets (all inside the original TRAIN rules, 8000..9999 excluded): P16 = [0,8000) + [10000,18000) (16,000 windows). Reason for not using all 28,000: the forecaster caps at 4M rows (forecast8.py:112-113) and 28,000 windows x 500 rows = 14M, so 16,000 windows already give 8M rows; memory for the 8-rung stall rows is 90M x 32 floats = 11.5 GB at 28,000 windows. If the owner wants the faithful 28,000, the bank CPU doubles (add ~7 CPU-h forecaster, ~6 stall) and nothing else changes.

Costs below use the measured per-window and per-1M-row rates (one core); training rows/epochs estimated from the recipes. "est" = estimate.

| stage | work | command (driver) | CPU-h |
|---|---|---|---|
| S0 | build train6, commit npz | `cd abr_v2 && python ../pipeline/puffer6.py build train6` | 0.75 wall, 1 runner |
| F1 | forecaster bank round 1, P16 x 5 behaviours (random 50% row subsample per shard to meet the 4M cap, float16) | `python retrain14.py bank fc --lo A --hi B --out DIR` | 16000 x 0.83 s = 3.7 |
| F2 | train round 1, 5 seeds (4M rows x 16 epochs x 17 s/M = 18 min each) | `python retrain14.py train fc --round 1 --seed k` | 1.5 |
| F3 | DAgger bank, [0,8000) with seed-0 round-1 net (1.15 s/window) | `python retrain14.py bank fcdag --lo A --hi B` | 2.6 |
| F4 | train round 2 (final rc14 nets), 5 seeds | `... train fc --round 2 --seed k` | 1.5 |
| T | TTP parity14 sets 5..9: examples for 9,000 windows (0.15 s/window = 0.4 h per set, regenerated per set so sets are independent of each other; no data transfer) + training (est 2-2.7 h per set) | `python retrain14.py ttp --set k` | 5 x (0.4 + 2.3) = 13.5 (est) |
| S1 | stall10 bank, P16 x 4 behaviours x 8 rungs, trigger = old abandon9c_s0 | `python retrain14.py bank stall --lo A --hi B` | 16000 x 1.17 s = 5.2 |
| S2 | stall10 training, 5 seeds, 8 epochs, ~46M rows (3 s/M/epoch = 18 min each, 7 GB RAM each) | `python retrain14.py train stall --seed k` | 1.5 |
| A1 | abandon bank b (fb_p0 with new rc/ttp, rule A1), [0,8000) | `... bank ab --tag b --lo A --hi B` | 2.7 |
| A2 | train b, 5 seeds | `... train ab --tag b` | ~0.4 (est) |
| A3 | abandon bank c (on-policy cand14c, trigger b, needs new stall nets), [10000,18000) | `... bank ab --tag c` | 8000 x 1.26 s = 2.8 |
| A4 | train c, 5 seeds; `eval` threshold table | `... train ab --tag c; ... eval` | ~0.4 (est) |
| E | per-seed price recalibration on TRAIN-select (8000..8999) with `r10.py calfit` using the new nets (the old prices were calibrated on the old ladder) | existing script, new spec | ~3 (est, same as r10b's calfit) |
| Total V1 | | | ~39 CPU-h (F 9.3, T 13.5, S 6.7, A 6.3, E 3) |
| V2..V5 | training only (section 4) | | +~17.5 (sum of the table; V3 and V4 forecaster runs share nothing, 3 CPU-h each) |
| Grand total | | | ~57 CPU-h |

Critical path with 10 runners (wall, estimate): S0 0.75 h; F1/S1 shards 0.75 + 1.05 h (5 runners); F2 0.3; F3 0.5 (5 runners); F4 0.35; T runs in parallel on the other 5 runners (~2.8 h); S2 ~0.35 per seed on 5 runners after S1; A1 0.3 (10 runners), A2 0.1, A3 0.3, A4 0.1. About 5-5.5 h wall for V1 plus ~1 h of git hand-offs, then V2..V5 ~1.5 h on 10 runners (V2 needs 15 seed-trainings of ~20 min, V3 10, V4 5, V5 15 trainings spread over 10 runners).

## 6. Runner assignment, bootstrap, data flow

Branch/data layout. Code branch `claude/r14-w3-rt` off claude/r14-w3 (holds retrain14.py, specs, driver docs); a data-only branch `claude/r14-w3-rt-data` (never merged) holds banks and the train6 cache as chunks of <= 80 MB (GitHub limit 100 MB), one commit per chunk and per runner so pushes never conflict; trained nets (0.1-0.5 MB each) go to `pipeline/r14/w3/retrain/models14/<variant>/` on the code branch under a per-runner subbranch `claude/r14-w3-rt-r{N}`. Each runner commits only its own files.

Runner bootstrap (identical for all 10):
```
git clone https://github.com/lFalcoNl/fc-abr-ml && cd fc-abr-ml && git checkout -b claude/r14-w3-rt-r$N origin/claude/r14-w3-rt
pip install torch scipy numpy "git+https://github.com/itu-p1203/itu-p1203.git@124b07dc4ffdcb11ea45f995476ddcf92e4dc28a"
export LADDER14_BASE=$PWD LADDER14_MAIN=$PWD
git fetch origin claude/r14-w3-rt-data && git checkout origin/claude/r14-w3-rt-data -- datasets/puffer     # train6 + rp13 caches
```
Window caches: rp9, windows4_dev/test are tracked in the repo already (clone gets them). `windows6_rp13.npz` and `windows6_train6.npz` are untracked and ignored (.gitignore:186), so R0 force-adds them to the data branch (8.6 MB and ~43 MB) after S0; nobody else touches Puffer. The runners that cannot reach the data branch can rebuild RP13 (~20 min) or train6 (~45 min) themselves with the puffer6 command above (network works through the proxy).
Resumability: every bank command writes one `part_<lo>.npz` per 250 windows and skips existing parts (the stallnet10/abandonnet9 convention, stallnet10.py:119, abandonnet9.py:140; the driver must follow it for forecaster and TTP banks); training commands write one net file per seed and skip it if present; a runner can be killed and restarted and `git pull` the data branch to see what is done. Training loops are not resumable within a seed (18-40 min each), acceptable.
Memory: forecaster training holds the 4M-row bank (x 28 + fut 64 floats = ~1.5 GB float32) per process; stall training holds ~7 GB; run them one per runner. TTP examples ~2.4M rows/step per set, small.

| runner | t = 0 | then | then |
|---|---|---|---|
| R0 | S0: build train6, push to data branch (everyone waits ~0.75 h, set up env meanwhile) | T set 5 | S2 stall seed 0 |
| R1..R5 | F1 shard (3,200 windows each, 0.74 h), push | S1 shard (3,200 windows, 1.0 h), push | F2 seed k (needs all F1 shards), F3 shard (1,600 windows), F4 seed k |
| R6..R9 | T sets 6..9 (2.7 h each, no inputs from others) | S2 stall seed k (needs all S1 shards) | A1 shard, A3 shard |
| all | | A1 (b bank) as 10 shards of 800 windows, A2 (R1), A3 (c bank) 10 shards of 800 windows, A4 (R1) | V2..V5 trainings; E on R1..R5 |
The two hand-offs that need a human/scheduler check: F2 needs all five F1 shards (poll the data branch), A1 needs the final F4 nets, T sets, and A3 needs S2 nets and A2 nets. Small model files make these cheap.

## 7. Caveats and open items

- No part of this was run end to end; benchmarks use rp9 windows (easy tail) so train6 per-window cost may differ (slower on slow links where more abandonments and stalls happen). The first runner step should time 50 windows of each bank and the TTP step-1 training and re-estimate before committing the whole budget.
- ladder14 tells the planner a buffer cap of 12 s while the true limit at the top rung is 30 s (README_ladder14 open items). Training under `install()` uses the 12/30 dynamics; the nets cannot see buffer > 10 s through the stall feature clip. If the coordinator changes the cap semantics, banks must be regenerated.
- The stall net depends on a trigger and the trigger on the stall net (section 1.3); this plan breaks the cycle with the old trigger in S1. Optional second pass after A4: rerun S1 labels with the new `abandon14c_s0` (+~5.2 CPU-h bank, +1.5 train) only if the first-pass held-out AUC is poor.
- Selection and thresholds: choosing a variant or thresholds must use only dev data (odd rp9/RP13 positions, recording-disjoint where the nets were trained on dev windows; Option A has none of that issue) and the existing LEDGER discipline; the final per-seed thresholds are for T1's calibration.
- ladder14 does not change the nominal Yin QoE inputs the nets learn from (bitrate in Mb/s as the quality term); nothing here makes the planner VMAF-aware.
