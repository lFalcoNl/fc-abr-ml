# Pensieve port: design decision recorded before any full R19 run (written 2026-11-12 23:58 UTC)

- Run 1 (train/r19_a3c, started 23:26 UTC): training env = released env structure with the R19 setting changes, WITHOUT dash.js fastSwitch replacement.
- Diagnostic (only data seen): epoch-15000 checkpoint on the first 200 slow windows of R19 half A in sim15: stall 11.36 s/session in sim15 vs 3.03 s in the
  training env on the same windows. sim15 option ablation on the same windows: replace=False -> 2.35 s, qc_delay 0 -> 11.43 s. The gap is the fastSwitch
  replacement (21.6 re-requests per session), which the R19 player (dash.js 4.7.4 default, sim15 Opts.replace=True) applies to every svc arm.
- With replacement modelled in the training env (train_r19.py --fastswitch), the env reproduces sim15 on those windows: 11.42 s vs 11.36 s, per-window corr 0.92.
- Decision (fixed now, before any full-half result of either model): the arm "pensieve" = run 2 (--fastswitch, otherwise identical procedure, seeds and
  100,000 iterations, last checkpoint). Run 1 is kept and reported as a sensitivity ("pensieve_norepl"), whatever the results.
- Reason: the task asks for the simulator's own model where possible and changes only where the setting forces them; the replacement is part of the
  player every arm runs in (setting), and the released env omits it only because the 2017 player did not replace segments.

## Restart 1 (2026-11-13 00:32 UTC)
- A container restart (~00:30 UTC) killed both training runs: r19_a3c had logged to epoch 36700 (last checkpoint 35000),
  r19_a3c_fs to epoch 18000 (last checkpoint 15000).
- Both resumed from their last.pt (35000 / 15000) with the same command and procedure (train_r19.py resume branch: network, both
  RMSProp slot states, 16 agent RNG states and 16 env states restored; at a checkpoint every agent is at a video boundary, so
  q = last = DEFAULT_QUALITY is exact). Torch RNG is not used by training. Validation is seeded per call.
- Log rows after the checkpoint epoch were moved out of log_central.tsv / log_test.tsv into *_lost_by_restart1.tsv (kept, not used).
  wall_s restarts from 0 in rows after the checkpoint.

## Completion (2026-11-13 ~03:45 UTC)
- r19_a3c finished 100,000 epochs (TRAIN_DONE, 7844 s after resume); r19_a3c_fs finished 100,000 (10250 s after resume). Last checkpoints
  exported: pensieve = r19_a3c_fs ep 100000 (sha256 8c4672d4...), pensieve_norepl = r19_a3c ep 100000. Results: PENSIEVE_PORT.md.
