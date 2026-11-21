#!/bin/zsh
# Wait for the P7 mu=16 Pensieve training to exit, then run the final gate and
# the FC-ABR control, both at MU_REBUF=16. Writes P7_DONE.marker at the end.
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/pensieve
PY=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/.venv-ml/bin/python3
# poll until no train.py actor_mu16 process remains
while pgrep -f "train.py.*actor_mu16" >/dev/null 2>&1; do
  sleep 20
done
echo "[chain] P7 training process gone at $(date)" > P7_DONE.marker
echo "[chain] running final gate at MU_REBUF=16" >> P7_DONE.marker
MU_REBUF=16 TORCH_NUM_THREADS=6 OMP_NUM_THREADS=6 $PY gate_final.py \
  --ckpt actor_mu16.pt --gate-seeds 999 --out gate_final_mu16.json \
  >> gate_final_mu16.log 2>&1
echo "[chain] gate exit=$? -> gate_final_mu16.json" >> P7_DONE.marker
echo "[chain] running FC-ABR control at MU_REBUF=16" >> P7_DONE.marker
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/fcabr
MU_REBUF=16 TORCH_NUM_THREADS=6 OMP_NUM_THREADS=6 $PY p7_control_mu16.py \
  >> analysis/p7_control_mu16.log 2>&1
echo "[chain] control exit=$? -> analysis/p7_control_mu16.json" >> /Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/pensieve/P7_DONE.marker
echo "[chain] ALL DONE at $(date)" >> /Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/pensieve/P7_DONE.marker
