# runner-2 S1 stall bank: paused by owner (2026-11-04 ~00:28Z)

Finished parts (16 of 32 for shards K=0..3 of 8): part_00000, 00250, 00500, 00750, 02000, 02250, 02500, 02750,
04000, 04250, 04500, 04750, 06000, 06250, 06500, 06750 (out/V1/bank/stall/). Shards were stopped by PID; partial `.tmp.` files
are not committed and are regenerated on resume.

Resume (from pipeline/r14/w3/retrain, after `git pull origin claude/r14-w3` on branch r14-w3-runner-2; the stub wrapper
retrain14_nop1203.py is the one to use, since itu_p1203 is not installed on this runner):

    cd pipeline/r14/w3/retrain && mkdir -p logs
    for K in 0 1 2 3; do nohup setsid nice -n 19 python3 retrain14_nop1203.py bank stall --shard $K/8 > logs/bank_stall_$K.log 2>&1 & done

Finished parts are skipped on rerun. If the log shows "itu_p1203 stub: P.1203 was requested", stop and report.
