# W3 resume (owner pause, 2026-11-04 ~00:30Z)

State at pause (branch claude/r14-w3; LEDGER lines on main: 7a536960 protocol/gate, ddafdf5e round 1, 639c7ca2 round 2, 89f2ee22 retrain):
- Round 0: r11c on the real ladder (ladder14/) loses Yin QoE and VMAF to the dash.js ports (startup fill at rung 0).
- Round 1 (round1/, cb491de1): pick g8 = startup fix + stall_weight 12 + stall_price x0.5 + VMAF term (lam 0.09441).
- Round 2 (round2/, a5c23265): pick h2 = g8 + lam x4. Only scored losing cell: hard / released Fugu / mean VMAF -3.5 [-4.5,-2.7].
- Round 3 (round3/, 15cfd12e): grid written, NOT RUN, NO LEDGER line yet. grid.json sha256 25724fe8df951ff48decd904a7cb0fb5eb53de236bf03f1b5da6896dfdf9320d; variants k2 (stall_price 0), k3 (+low_dl_ratio 1.0), k5 (slow-link adaptive VMAF weight), k6 (k5 + stall_price 0).
- No candidate has reached the dev-holdout gate. r11c stays.
- Retraining (retrain/): driver retrain14.py; runners use retrain14_nop1203.py (stub itu_p1203; P.1203 is not a training input). train6 on branch r14-w3-data (sha256 491a57ff...).

Resume, W3 session (this machine, from /home/user/fc-abr-ml):
1. Log round 3's LEDGER hypothesis on main (grid sha256 above, sample b039ac17, the round-2 selection rule, reference h2).
2. cd pipeline/r14/w3/round3 && nice -n 19 python3 -I grid_run3.py play --stage 1 && python3 -I grid_analyze3.py --stage 1
   then python3 -I grid_run3.py play --stage 2 && python3 -I grid_analyze3.py --stage 2 && python3 -I grid_run3.py gzip
   (resumable: rerunning skips finished windows). Commit with git add -f (results/runs are gitignored).
3. A feasible 5-seed pick -> holdout gate with W4's analysis14.py/power14.py (claude/r14-w4 c5448f2) on the odd positions of 7a536960.

Resume, retrain runners (each in its own session, from its clone; every command is resumable, rerun identically).
Use the wrapper (no package install): cd pipeline/r14/w3/retrain, prefix each with nohup setsid nice -n 19 and suffix > logs/<name>.log 2>&1 &
- runner-1 (session_01DiwyE54LQAvhYYvris5seC): python3 retrain14_nop1203.py bank forecaster --stage r1 --shard K/N for K=0..N-1 (N = its parallel count; all 64 parts), then push_outputs.sh -> branch r14-w3-runner-1.
- runner-2 (session_01DiwyE2xqhQg4y4xVPiXrxJ): python3 retrain14_nop1203.py bank stall --shard K/8 for K=0,1,2,3, then push_outputs.sh -> r14-w3-runner-2.
- runner-3 (session_01DiwyE2whzF1hs7WwPQorz5): same with K=4,5,6,7 -> r14-w3-runner-3.
- runner-4 (session_01DiwyE4tmRqyiHs3jbFpDX4): python3 retrain14_nop1203.py bank ttp --shard K/N (36 parts), then train ttp --variant V1 --seed S for S=0..4, eval ttp --variant V1, push_outputs.sh -> r14-w3-runner-4.
Check progress anywhere with: python3 retrain14_nop1203.py status.
Phase 2 after these (see retrain/RUNNER.md): merge forecaster r1 -> train F2 seeds 0-4 -> DAgger bank -> F4; train stall seeds; abandon banks b, c.

## 06:01Z status
- Pre-check (240 burned rp13 windows, LEDGER main 74ced66e, list 8865d7ed) sent to W1; awaiting rows. Holdout look (gate14 e2111ba0) held; freeze after the pre-check.
- runner-7 abandon V1 done (r14-w3-runner-7 f51c90c7): simulator-labelled held-out, 606 windows but only 15 stalling downloads; AUC 0.875-0.894; thr 0.2 catches 0.27-0.47 at 0.010-0.020 false alarms/window. No comparison yet with the incumbent abandon9c on the same checks, and sim labels are not browser labels (T1). Kept in reserve: used only if the pre-check shows trigger-caused losses (then screened against the incumbent, LEDGER first).
