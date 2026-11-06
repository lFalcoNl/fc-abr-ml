#!/bin/bash
cd "$(dirname "$0")/../../w3/cand15"
export R15_PLAN_K=76 R15_FC_DIR=/home/user/fc-abr-ml/pipeline/r14/w3/progF/lc/models/r150 R15_RQ_MAP=/home/user/fc-abr-ml/pipeline/r14/w3/progF/lc/models/r150/rq_map.json R15_SELNPZ=/home/user/data/sel_windows.npz
for m in n3c clv_n3c clv_pick; do
  for k in 0 1 2 3; do nice python3 -I ../../x2/diag/diag_run.py $m $k/4 > /home/user/x2_logs/diag_${m}_$k.log 2>&1 & done
  wait; echo "MODE DONE $m"
done
echo DIAG_RUNS_DONE
