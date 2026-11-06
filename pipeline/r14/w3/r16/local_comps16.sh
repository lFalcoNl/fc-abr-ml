#!/bin/bash
# R16: the 4 comparator arms run on the W3 dev box (the released puffer adapter is built and stamp-verified here; it does not build on runners).
# Jobs: SEL 1200 under final_j0/final_j2 (-> runs/m/r16sel_comps_j<m>), and the twin lists w1scr/calib_slow under none_j0..4/final_j0..4
# (-> runs/m/r16twin_<list>_comps_<profile>). Same commands as r16/runner16c.sh / runner16w.sh; 4 shards per command.
set -uo pipefail
W3=$(cd "$(dirname "$0")/.." && pwd); C=$W3/cand15; PR=$W3/r16/profiles; MR=$W3/progF/lc/models/r150
COMMON="--plan-k 76 --fc-dir $MR --rq-map $MR/rq_map.json"
job() {  # job LIST OUT PROFILE
  local L=$1 O=$2 P=$3
  for k in 0 1 2 3; do
    ( cd $C && nice python3 -I run_screen2.py --list lists/$L.json --variants comparators_thr_rmpc.json --out $O $COMMON --fidelity $P --shard $k/4 &&
               nice python3 -I run_screen2.py --list lists/$L.json --variants comparators_bola.json --bola-fix --out $O $COMMON --fidelity $P --shard $k/4 &&
               nice python3 -I $W3/r16/run_fugu_c.py --list lists/$L.json --variants $W3/r16/comparators_fugu.json --out $O $COMMON --fidelity $P --shard $k/4 ) > /tmp/lc16_${O}_$k.log 2>&1 || echo "FAIL $O $k" &
  done
  wait
  for k in 0 1 2 3; do [ "$(grep -c '^DONE' /tmp/lc16_${O}_$k.log)" -ge 3 ] || { echo "SHARD FAILED $O $k"; tail -3 /tmp/lc16_${O}_$k.log; exit 1; }; done
  echo "DONE $O $(date -u +%TZ)"
}
if [ "${1:-}" = dev4 ]; then                                  # coordinator 16:21Z: the 392 dev4 primary windows only
  export R15_SELNPZ=/home/user/dev4_windows.npz             # dev4 is not a weekly cache: runner-mode loader (sha-checked against lists/dev4_windows.sha256)
  for P in none_j0 none_j1 none_j2 none_j3 none_j4 final_j0 final_j1 final_j2 final_j3 final_j4; do job dev4 r16twin_dev4_comps_$P $PR/$P.json; done
  echo LOCAL_COMPS_DONE dev4; exit 0
fi
for m in 0 2; do job sel r16sel_comps_j$m $PR/final_j$m.json; done
for L in w1scr calib_slow; do for P in none_j0 none_j1 none_j2 none_j3 none_j4 final_j0 final_j1 final_j2 final_j3 final_j4; do job $L r16twin_${L}_comps_$P $PR/$P.json; done; done
echo LOCAL_COMPS_DONE
