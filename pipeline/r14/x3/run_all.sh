#!/bin/bash
# X3 driver: wait r1 bank -> r1 seed-0 net (lc_train.train_seed) -> DAgger bank -> all variants (stage.sh, 4 parallel).  Resumable.
X3=/home/user/fc-abr-ml/pipeline/r14/x3; export X3_OUT=/home/user/x3out; L=$X3_OUT/logs; B=$X3_OUT/bank_f100
until [ $(ls $B/r1/part_??.npz 2>/dev/null | wc -l) -ge 96 ]; do sleep 30; done
cd /home/user/fc-abr-fable/abr_v2
[ -f $B/rc8_f100r1_s0.pt ] || TORCH_THREADS=4 python3 -I $X3/x3bank.py r1s0 > $L/r1s0.log 2>&1
for k in 0 1 2 3; do nice python3 -I $X3/x3bank.py dag $k/4 > $L/bank_dag_$k.log 2>&1 & done; wait
[ $(ls $B/dag/part_??.npz | wc -l) -ge 32 ] || { echo DAG_FAIL; exit 1; }
echo B0 G14 A1 A2 Bq1 Bq2 C4 C2 D128 E1 F1 D512 | tr ' ' '\n' | xargs -P 4 -I{} $X3/stage.sh {} > $L/stages.log 2>&1
echo ALL_DONE >> $L/stages.log
