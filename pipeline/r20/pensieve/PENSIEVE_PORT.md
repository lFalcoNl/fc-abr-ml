# Pensieve (Mao et al., SIGCOMM 2017) as an R20 comparator arm: port, reproduction, retraining, results

Written 2026-11-13 (UTC). Work dir `/home/user/r20_work/pensieve`. Decisions taken before any full run: `DESIGN_NOTE.md` (incl. the restart record).
Everything here is development data only (training: train6 windows of 2022-01; evaluation: R19 halves A/B, already used). No reserved, sealed
or never-read data was opened. R19n (tree 4c6f982e) and R15 (tree b92fedba) are unchanged (tree hashes re-checked after adding the arm).

## 1. Released code and what it defines

- Source: `github.com/hongzimao/pensieve` @ `1120bb173958dc9bc9f2ebff1a8fe688b6f4e93c` (`ext/src`, `ext/COMMIT`): `sim/` (multi_agent.py, a3c.py,
  env.py, rl_test.py), `test/` (fixed_env.py, rl_no_training.py, models/pretrain_linear_reward.ckpt), `rl_server/rl_server_no_training.py`.
  Reference per-chunk logs of the released TF model on the 142 HSDPA test traces (`log_sim_rl_*`) and the envivio size files come from
  `godka/Pensieve-PPO` (`ext/ppo/r/src`; commit not recorded by the earlier attempt).
- State (S_INFO 6 x S_LEN 8, rolled one column per chunk): last bitrate / max bitrate; buffer s / 10; last chunk throughput (bytes/ms/1000);
  last download time s / 10; next chunk size per rung (MB); min(chunks left, cap)/cap.
- Reward (linear QoE, Mbps): bitrate - REBUF_PENALTY * rebuffer_s - |bitrate change|, REBUF_PENALTY 4.3 = top bitrate (4300 kbps) in Mbps.
- Network/A3C: per-row branches 128 units (3 dense, 3 "conv1d"), dense 128, softmax actor / linear critic; 16 agents, TRAIN_SEQ_LEN 100,
  GAMMA 0.99, actor lr 1e-4, critic lr 1e-3, TF1 RMSProp; actions sampled by `(cumsum(p) > randint(1,1000)/1000).argmax()`, seed 42;
  entropy weight: code ships the constant 0.5, sim/README.md prescribes starting at 1-5 and reducing to 0.1 "after at least 100,000 iterations".
- Quirks of the released graph, kept as released: each tflearn conv_1d sees a length-1 sequence, so only tap 1 of the 4-tap kernel touches
  the data (an affine map); the 6th branch reads row 4 last column, not row 5, so the network never sees "chunks left".

## 2. Re-implementation (TF1 cannot run here)

TF1 needs Python <= 3.7; the machine has Python 3.13 and torch. Port: `code/pensieve_torch.py` (same parameter names/shapes as the TF
checkpoint, tflearn initialisers, TF1 RMSProp incl. rms slot initialised to 1 and eps inside the sqrt, summed actor loss + entropy term,
mean-square critic loss, 16 per-agent gradients applied one after another), `code/tfckpt.py` (reads the TF V2 checkpoint bundle without TF).

**Reproduction check** (`code/repro_released.py`, `out/repro_sorted.json`): the released checkpoint loaded into the port, run in the
released test env (test/fixed_env.py, only transliterated to Python 3) with the released 6-rung / 4-s / 48-chunk setting and test loop on the
142 released test traces, against the released TF model's own logs. Tolerance set in advance: mean QoE within 1 % and per-trace correlation
>= 0.99. Result: **142/142 traces bit-identical bitrate sequences (chunk agreement 1.000), mean QoE per chunk 0.92496 vs 0.92496, mean QoE
sum 43.473 vs 43.473 (difference 0)**. (With os.listdir instead of sorted trace order the RNG stream is consumed in another order: agreement
0.847, mean 0.9223 vs 0.9250, -0.3 %, corr 0.986; the reference logs correspond to sorted order.) This verifies the forward pass and decision
rule exactly; the training rule is re-implemented from the code (autograd of the released losses) and cannot be compared numerically with TF.

## 3. Changes forced by our setting (and only those) — `code/train_r19.py`

| item | released | here | why |
|---|---|---|---|
| A_DIM / rungs | 6 | 8 | R19 media ladder (`code/ladder_r19.json` = sim tree media table) |
| VIDEO_BIT_RATE (reward + state) | 300..4300 | nominal 145, 365, 730, 1100, 2000, 3000, 4500, 6000 kbps | ladder |
| REBUF_PENALTY | 4.3 | 6.0 | = top bitrate in Mbps, the paper's rule |
| chunk sizes | envivio | media table, segments 0-49 | ladder |
| chunk length / video length | 4 s / 48 | 2 s / 50 (CHUNK_TIL_VIDEO_END_CAP 50) | R19 sessions: 50 segments of play |
| first chunk rung | 1 | 2 | harness's fixed start rung for svc arms |
| buffer limit | 60 s + 500 ms sleeps | dash.js targets used by the player (12 s, 30 s at top rung), 2 s start | player |
| network | mahimahi trace, 80 ms RTT, 0.95 payload | sim15 download model (per-second capacity of the window, window RTT, loop), 0.36 s quality-change dead time | "simulator's own network model" |
| fastSwitch replacement | none | modelled (`--fastswitch`, arm run) | R19 player (dash.js 4.7.4 default, sim15 Opts.replace) re-requests buffered segments after an up-switch for every svc arm; decided before any full run, `DESIGN_NOTE.md` |
| entropy weight | 0.5 constant in code | 1.0 -> 0.1 linear over 100,000 iterations | sim/README.md training recipe |
| validation | every 100 epochs, rl_test on test traces | every 500 epochs on 284 rp13+rp9 windows | cost; validation is logged only, never used to pick a model |

Kept at released values: S_LEN 8, network sizes, 16 agents, TRAIN_SEQ_LEN 100, GAMMA, both learning rates, RMSProp, RAND_RANGE rule,
delay noise U(0.9, 1.1), random trace + random start per video, first transition of each batch dropped, SMOOTH_PENALTY 1, BUFFER_NORM 10.

## 4. Training

- Data: `sel_windows.npz` of the sim tree (`pipeline/r14/w3/cand15/lists`), set **train6 = 916 windows** of Puffer 2022-01-01..14, the
  development period the FC-ABR models were trained on (train6 per R15/R14 docs: `fcabr/PIPELINE.md`, `cand15/lists/SPLIT.md`; DECISIONS
  2026-11-04 18:50Z "the same training traces the ML used (train6)"); a 916-window subset of that pool. Validation logging used the 284
  rp13 (2023-12) + rp9 (2024-07) windows of the same file (already-used data; logging only — disclosed because older rules said not to
  re-analyse RP13). No R19 window and no never-read month was used in training.
- Runs (PyTorch, 1 thread each, 100,000 iterations = central epochs, checkpoint every 5000; rule: **last checkpoint**, fixed before training):
  `train/r19_a3c_fs` (`--fastswitch`) -> arm **pensieve** (actor sha256 8c4672d4...); `train/r19_a3c` (no replacement) -> sensitivity
  arm **pensieve_norepl** (sha256 in `pensieve20/pensieve_r19_norepl_meta.json`).
- Restart: a container restart at ~00:30 UTC killed both runs (at epochs 36700 and 18000); both were resumed from their last checkpoints
  (35000 / 15000) with full optimiser, RNG and env state (DESIGN_NOTE.md "Restart 1"); the 1700 / 3000 epochs logged after those
  checkpoints were discarded from the curves (kept in `*_lost_by_restart1.tsv`). Wall time after resume: 7844 s and 10250 s.
- Curves (`out/curves.md`; train reward = mean of logged per-epoch average reward over the last 5000 epochs; val = sum of chunk rewards
  per validation window, sampled actions):

| epoch | fs: train | fs: val mean | fs: val rebuf s | norepl: train | norepl: val mean | norepl: val rebuf s | beta |
|---|---|---|---|---|---|---|---|
| 5000 | 83.8 | 173.9 | 3.62 | 161.0 | 236.8 | 1.84 | 0.98 |
| 20000 | 170.5 | 236.1 | 2.13 | 193.2 | 244.9 | 0.76 | 0.84 |
| 40000 | 165.3 | 239.5 | 2.38 | 201.6 | 246.5 | 0.44 | 0.66 |
| 60000 | 174.7 | 149.7 | 17.58 | 204.4 | 249.3 | 0.84 | 0.48 |
| 80000 | 186.3 | 235.8 | 2.89 | 208.5 | 249.7 | 0.65 | 0.30 |
| 100000 | 188.1 | 241.5 | 1.29 | 207.8 | 251.2 | 0.61 | 0.12 |

  The no-replacement run plateaus smoothly from ~50k epochs. The fastSwitch run is noisier (validation collapses at 25k, 35k, 60k, 65k with
  12-18 s rebuffering, then recovers) and its training reward rises slowly to ~188 at the end; it ran the full 100,000 iterations and the last
  checkpoint was taken as fixed in advance (no checkpoint picking on validation). Final policy entropy 0.03 (near-deterministic).

## 5. Arms

- Simulator (`/home/user/r20_work/cand20/tree/pipeline/r14/pensieve20`, off by default): `pensieve20.py` (numpy forward, hash-checked
  weights, released state/decision rule, per-session RandomState(42) as the released server), `run_pensieve.py` (adds the arm to sim14's
  policy table in-process; svc arm like the Puffer arms: fixed start rung 2, no abandonment, consulted once per new segment), job entries in
  `cand20/tools/run_comp.py` and `cand20/run_variant.sh`: `./run_variant.sh pensieve A|B OUTDIR N` (and `pensieve_norepl`). Not part of `comps`.
  numpy vs torch forward on 2000 random states: max |dp| 5e-5, argmax agreement 1.000.
- Browser kit: branch **claude/r20-pensieve** (from claude/r20-pilot-kit 78932e52), commit 3282d48c, pushed. `realdash14/decider14.py`
  PensieveSession (svc arm `svc:pensieve`, synchronous /decide like RobustMPC/Fugu, no abandonment) + a generic warm-up hook: a session that
  defines `warmup()` runs it when the decider session is created, which happens before session.py loads the player page and starts the
  clock; only Pensieve defines it (other adapters unchanged — they could get the same hook by defining warmup()). `play20.py`: optional slot
  `pensieve`. Parity (`realdash14/pensieve_parity.py`, `out/parity_adapter.json`): 200 half-A sessions, 9,800 decisions replayed through
  the adapter: **0 disagreements** with the simulator arm.
- Decision latency (`out/latency_sim.json`, sim15, 1 thread, 9,800 decisions): mean 0.070 ms, p50 0.063, p95 0.105, p99 0.152, max 8.3 ms.
  Browser adapter (parity replay): p50 0.076 ms, p99 0.178 ms, max 1.19 ms; warm-up <= 0.53 ms. For reference R19n in the same simulator
  tool: mean 13.7 ms, p99 30.0 ms (`cand20/runs/latency.json`).

## 6. Results in the simulator (sim15, R19 evaluator), scored with `cand20/score_variant.py` (B = 10,000, seed 20050)

Rows: `runs/pensieve_{A,B}/pensieve.jsonl`, `runs/pensieve_norepl_{A,B}/`; scores `runs/*/score.{txt,json}`; full tables `out/tables.md`.
Reference rows: committed R19 rows (`/home/user/desc_work/sim`). Each half: 3000 windows.

| stratum / half | metric | pensieve | pens._norepl | R19n | dash.js Thr | dash.js BOLA | RobustMPC | Fugu |
|---|---|---|---|---|---|---|---|---|
| slow A (1537) | Yin QoE | 2260.0 | 1755.5 | 2433.8 | 1877.3 | 1757.9 | 1542.0 | 1548.1 |
| | VMAF | 80.80 | 86.21 | 88.87 | 83.57 | 81.05 | 84.59 | 88.05 |
| | VMAF p5 | 66.25 | 70.53 | 75.13 | 63.98 | 47.19 | 64.91 | 75.40 |
| | share with stall | 0.530 | 0.854 | 0.222 | 0.584 | 0.556 | 0.854 | 0.895 |
| | stalls/session | 4.035 | 8.133 | 0.855 | 1.411 | 1.089 | 3.228 | 6.774 |
| | start-up s | 1.110 | 1.110 | 1.110 | 1.055 | 1.055 | 1.110 | 1.110 |
| | switches | 2.90 | 7.76 | 6.73 | 9.44 | 11.87 | 18.04 | 20.17 |
| slow B (1463) | Yin QoE | 2390.9 | 1892.3 | 2536.6 | 1945.1 | 1831.0 | 1636.9 | 1603.5 |
| | VMAF | 82.07 | 86.98 | 89.43 | 84.24 | 81.71 | 85.26 | 88.76 |
| | VMAF p5 | 68.10 | 72.35 | 76.26 | 64.97 | 48.02 | 65.97 | 76.83 |
| | share with stall | 0.534 | 0.842 | 0.213 | 0.577 | 0.548 | 0.844 | 0.893 |
| | stalls/session | 3.891 | 7.921 | 0.634 | 1.357 | 1.021 | 3.107 | 6.605 |
| | start-up s | 1.067 | 1.067 | 1.067 | 1.016 | 1.016 | 1.067 | 1.067 |
| | switches | 2.81 | 7.61 | 6.68 | 9.54 | 11.86 | 17.89 | 19.81 |
| normal A (1463) | Yin QoE | 5731.2 | 5757.1 | 5702.1 | 5671.7 | 5653.3 | 5455.3 | 5567.7 |
| | VMAF | 97.31 | 97.33 | 97.23 | 97.08 | 96.87 | 97.07 | 97.27 |
| | VMAF p5 | 95.39 | 95.39 | 94.91 | 94.35 | 92.78 | 94.32 | 95.42 |
| | share with stall | 0.021 | 0.025 | 0.001 | 0.027 | 0.023 | 0.029 | 0.033 |
| | stalls/session | 0.041 | 0.114 | 0.001 | 0.036 | 0.027 | 0.069 | 0.117 |
| | start-up s | 0.133 | 0.133 | 0.133 | 0.133 | 0.133 | 0.133 | 0.133 |
| | switches | 1.17 | 1.17 | 1.31 | 1.48 | 1.67 | 6.02 | 5.25 |
| normal B (1537) | Yin QoE | 5741.6 | 5764.6 | 5716.6 | 5684.1 | 5664.7 | 5474.7 | 5578.3 |
| | VMAF | 97.30 | 97.33 | 97.24 | 97.11 | 96.95 | 97.10 | 97.27 |
| | VMAF p5 | 95.32 | 95.37 | 95.03 | 94.33 | 93.08 | 94.47 | 95.41 |
| | share with stall | 0.015 | 0.020 | 0.001 | 0.025 | 0.021 | 0.023 | 0.027 |
| | stalls/session | 0.029 | 0.073 | 0.002 | 0.031 | 0.025 | 0.059 | 0.091 |
| | start-up s | 0.128 | 0.128 | 0.128 | 0.128 | 0.128 | 0.128 | 0.128 |
| | switches | 1.15 | 1.14 | 1.24 | 1.45 | 1.64 | 5.92 | 5.18 |

Paired pensieve - R19n (95 % recording-clustered CI): slow A Yin QoE -173.8 [-214.8, -133.3] (-7.1 %), VMAF -8.07, VMAF p5 -8.88,
stall share +0.308, stalls +3.18/session; slow B Yin QoE -145.7 [-188.9, -103.8] (-5.7 %), VMAF -7.37, VMAF p5 -8.16, stall share +0.321,
stalls +3.26; normal A Yin QoE +29.1 [+19.5, +38.4] (+0.5 %), VMAF p5 +0.48, stall share +0.020; normal B Yin QoE +25.0 [+16.2, +33.9]
(+0.4 %), VMAF p5 +0.28, stall share +0.014. All CIs exclude 0.

Reading: in slow networks Pensieve's Yin QoE (bitrate-based) is above all four other comparators but below R19n, with 4-6x R19n's
stalls (more than the dash.js rules and RobustMPC, fewer than Fugu) and the lowest mean VMAF of all arms on half A (second lowest, above BOLA, on half B); in normal networks it is slightly above R19n on Yin QoE/VMAF and at comparator level on stalls.
The low slow-stratum VMAF at R19n-level bitrate comes from a bimodal rung use: on 100 slow half-A sessions (parity dump) Pensieve's segments
were 29 % at rung 0, 15 % rung 4, 37 % rung 5, 17 % rung 7, and almost never rungs 1, 3, 6 (VMAF is concave in bitrate). Without the
fastSwitch replacement in training (pensieve_norepl) the policy up-switches often and the player's replacements drain the buffer:
16.8-17.5 s of stall per slow session.

## 7. Caveats

- A disclosed re-implementation (PyTorch) of the released code, retrained on our ladder; the released model itself cannot act on 8 rungs.
- The fastSwitch training environment is our modelling of the player; it reproduced sim15 on 200 diagnostic windows (stall 11.42 vs 11.36 s,
  per-window corr 0.92, run-1 epoch-15000 checkpoint, before any full run) but is not a released component.
- The arm's training run did not plateau cleanly (Section 4); the stop rule (100,000 iterations, last checkpoint) was fixed in advance.
- Validation every 500 instead of 100 epochs and on rp13/rp9 windows instead of released test traces; logging only.
- Only the forward pass / decisions are verified against the released model; gradient numerics against TF1 could not be checked.
