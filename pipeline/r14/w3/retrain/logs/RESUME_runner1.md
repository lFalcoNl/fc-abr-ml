# Runner 1, F1 forecaster bank round 1: paused by coordinator (owner pause)

Finished parts and logs are committed. Resume from the clone with the identical command:

    cd pipeline/r14/w3/retrain && mkdir -p logs
    for K in 0 1 2 3; do nohup setsid nice -n 19 python3 retrain14.py bank forecaster --stage r1 --shard $K/4 > logs/bank_fc_r1_$K.log 2>&1 & done

Finished parts are skipped on restart. Any .tmp.npz files are partial and will be rebuilt.
