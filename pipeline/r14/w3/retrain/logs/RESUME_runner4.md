# runner-4 TTP stage: paused by coordinator (owner pause)

State at pause: `bank ttp` has 16 of 36 parts in out/V1/bank/ttp/ (train_part_*.npz). Workers stopped by PID; no .tmp files left.
Not yet done: remaining 20 parts, the 5 V1 TTP sets, the V1 TTP eval.

Resume (from pipeline/r14/w3/retrain, in the r14-w3-runner-4 clone, itu-p1203 already installed):

    for K in 0 1 2 3; do nohup setsid nice -n 19 python3 retrain14.py bank ttp --shard $K/4 > logs/bank_ttp_$K.log 2>&1 & done
    # when all 36 parts exist, train the 5 sets (up to 4 at a time):
    for S in 0 1 2 3 4; do nohup setsid nice -n 19 python3 retrain14.py train ttp --variant V1 --seed $S > logs/train_ttp_$S.log 2>&1 & done
    python3 retrain14.py eval ttp --variant V1 > logs/eval_ttp_V1.log 2>&1

Banks skip finished parts, so rerunning the same command is safe. Do not use pkill -f or pgrep -f.
