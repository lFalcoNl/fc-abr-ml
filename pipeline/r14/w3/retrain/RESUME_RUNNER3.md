# runner-3 S1 stall bank (shards 4..7 of 8): PAUSED by owner

Status at pause: 12 stall parts written under out/V1/bank/stall/ (pushed to r14-w3-runner-3).
Remaining: the other parts of shards 4..7 (index % 8 in {4,5,6,7}); the driver skips finished parts.

Resume (from pipeline/r14/w3/retrain, one detached command per shard):

    for K in 4 5 6 7; do nohup setsid nice -n 19 env OMP_NUM_THREADS=1 python3 retrain14.py bank stall --shard $K/8 > logs/bank_stall_$K.log 2>&1 & done

Check: python3 retrain14.py status
Then commit: cd /home/user/fc-abr-ml && pipeline/r14/w3/retrain/push_outputs.sh
Note: stop jobs by PID only (no pkill -f / pgrep -f). Partial .tmp.npz files are discarded on resume.
