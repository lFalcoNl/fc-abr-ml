#!/bin/bash
# run the GATE cells one after another, 4 shards each (resumable)
cd "$(dirname "$0")/../../w3/cand15"
export R15_SELNPZ=/home/user/data/sel_windows.npz R15_PLAN_K=76
for c in "$@"; do
  for k in 0 1 2 3; do nice python3 -I ../../x2/gate/cell_sel.py $k/4 $c > /home/user/x2_logs/g_${c}_$k.log 2>&1 & done
  wait
  echo "CELL DONE $c"
done
echo ALL_CELLS_DONE
