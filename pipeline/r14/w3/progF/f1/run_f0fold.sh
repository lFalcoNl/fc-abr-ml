#!/bin/bash
# F1 fold-0 training (LEDGER 06ee059b), resumable: re-run after a container restart.
cd "$(dirname "$0")"
for arch in gru tcn; do
  if [ ! -f runs/${arch}_f0/fold0.json ]; then
    setsid nohup python3 -I -u train.py --data data --arch $arch --test-fold 0 --epochs 8 --max-minutes 150 --threads 2 --max-examples 3000000 --out runs/${arch}_f0 >> logs/train_${arch}_f0.log 2>&1 < /dev/null &
  fi
done
