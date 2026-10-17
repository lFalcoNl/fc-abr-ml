# Amendment: add Fugu (TTP-MPC, simulator-faithful approximation) to the baseline roster

Logged 2026-10-16, BEFORE any Fugu code was run, trained or scored, at FalcoN's request (a Puffer reviewer will
expect Puffer's own deployed algorithm). Adding a strong baseline can only make the comparison harder for the
ML. Scope: the "QoE non-inferior, fewer stalls" analysis line (analysis_nistall/, branch claude/nistall-analysis)
and, once the loop's LOCK is free, a proposed amendment to the PREREG3 roster. The locked pipeline files
(common.py, PREREG3 code) are NOT edited; the baseline is added by a separate module.

## What is reimplemented (from the paper only)
Yan, Ayers, Zhu, Fouladi, Hong, Zhang, Levis, Winstein, "Learning in situ: a randomized experiment in video
streaming", USENIX NSDI 2020 (arXiv 1906.01113). Puffer's source code has no licence file, so no code is
copied; the design follows the paper's description.
* **TTP (transmission time predictor):** one fully connected network per future step i = 1..5 (the paper
  trains a separate predictor for each chunk of the horizon); inputs = the last 8 chunks' sizes and
  transmission times plus the network state at decision time plus the size of the chunk to send; output =
  a probability distribution over transmission time in 21 bins (0.5 s wide, the last bin >= 10 s), trained
  with cross-entropy. Two hidden layers of 64 ReLU units.
* **Planner:** stochastic MPC over the ladder, horizon H chunks: dynamic programming over (step, buffer
  level, last rung) maximising the EXPECTED objective under the TTP distributions.

## Inputs: what this simulator can and cannot provide
Available here and used: past 8 chunk sizes (kbit) and transmission times (s), the segment throughputs they
imply, current RTT and the session's minimum RTT so far, buffer level, last rung, the candidate chunk size.
NOT available (the simulator replays per-second capacity, it has no TCP state): per-chunk congestion window
(cwnd), bytes in flight, and TCP's own delivery_rate estimate. They are omitted, not proxied.
Likely effect: Fugu's TCP inputs let it see congestion-control state that capacity history alone does not;
without them the TTP is a history-only predictor, so this approximation is probably WEAKER than deployed Fugu
at anticipating changes. On the other hand it is trained in the same simulator it is scored in (the
in-situ principle applied to this substrate), which helps it. Label everywhere: "TTP-MPC (simulator-faithful
approximation of Fugu)", never "Fugu".

## Objective
Fugu maximises SSIM-based quality minus switching minus stall time. Our ladder carries no SSIM, so the planner
maximises the evaluation metric's own terms, exactly as the MPC baselines do: segment bitrate (Mb/s) minus
16 x stall seconds minus |bitrate change|. Disclosed difference from the paper.

## Training data (Puffer TRAIN only)
PREREG3 TRAIN windows (Puffer days 2022-01-01 to 2022-01-14), the first 2000 in PREREG3 hash order. Chunk
records are generated in the simulator by three behaviour policies so that every rung is visited: the tuned MPC
baseline, BBA-0, and a uniformly random rung each segment. 85% of the windows (by hash) train, 15% validate
(early stopping on validation cross-entropy). Seed 0. No dev or test window is read.

## Tuning (the same rule as every baseline)
One tunable parameter, pre-registered grid: horizon H in {5 (paper default), 3, 8}. Chosen by the highest
pooled linear QoE on the 1500 Puffer dev windows, like the other baselines. Nothing else is tuned.

## Comparison and reporting
* The dev windows are rebuilt with pipeline/puffer.py; before scoring, the committed tuned-MPC metrics are
  re-simulated on the first 20 dev windows and must match the committed rows exactly (otherwise stop).
* TTP-MPC is scored on all 1500 dev windows and joined to the committed PREREG3 dev rows (P6, 5 seeds,
  pre-parity) by window name; the one-seed parity P16 is compared through its logged differences to MPC.
* Reported whatever they show: all 13 metrics and startup, ML vs TTP-MPC with recording-clustered bootstrap
  marks, TTP-MPC vs every other baseline, and whether TTP-MPC becomes the best baseline by pooled linear QoE
  (then it replaces MPC as the comparator of the "QoE non-inferior, fewer stalls" claim).

## Note added 2026-10-16, before the TTP was trained or any TTP-MPC score existed

The audit of 2026-10-16 (`AUDIT_2026-10-16.md`, section 2.3) found that the simulator hands a policy the RTT of
the second in which the next download starts, which on Puffer traces is the RTT measured during that download.
TTP-MPC therefore uses the RTT of the last completed chunk (the previous decision's value) as its RTT input,
in training (`fugu_train.py`) and in the policy (`ttp_mpc.py`). Nothing else changes.
