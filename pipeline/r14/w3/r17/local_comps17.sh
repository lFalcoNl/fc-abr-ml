#!/bin/bash
# R17 §5 simulator CONF (G8): the 4 comparator arms on conf17 = Tier S U Tier G, on the W3 dev box (the released puffer adapter is built and
# stamp-verified only here), profiles final_j0, final_j2 (evaluator, members 0+2) and none_j0 (descriptive) -> runs/m/r17conf_comps_<profile>.
# Same job() as r16/local_comps16.sh (4 shards per command); window npz = r17/draw-derived conf17 (runner-mode loader, sha-checked against
# cand15/lists/conf17_windows.sha256).  G13: rows only, nothing is scored or read here.
#   nohup bash pipeline/r14/w3/r17/local_comps17.sh > /tmp/lc17.log 2>&1 &
set -uo pipefail
W3=$(cd "$(dirname "$0")/.." && pwd); C=$W3/cand15; PR=$W3/r16/profiles; MR=$W3/progF/lc/models/r150
COMMON="--plan-k 76 --fc-dir $MR --rq-map $MR/rq_map.json"
export R15_SELNPZ=${CONF17_NPZ:-$W3/r17/draw/conf17_windows.npz}
[ "$(sha256sum $R15_SELNPZ | cut -d' ' -f1)" = "$(cut -d' ' -f1 $C/lists/conf17_windows.sha256)" ] || { echo "conf17 npz sha mismatch"; exit 1; }
job() {  # job LIST OUT PROFILE
  local L=$1 O=$2 P=$3
  for k in 0 1 2 3; do
    ( cd $C && nice python3 -I run_screen2.py --list lists/$L.json --variants comparators_thr_rmpc.json --out $O $COMMON --fidelity $P --shard $k/4 &&
               nice python3 -I run_screen2.py --list lists/$L.json --variants comparators_bola.json --bola-fix --out $O $COMMON --fidelity $P --shard $k/4 &&
               nice python3 -I $W3/r16/run_fugu_c.py --list lists/$L.json --variants $W3/r16/comparators_fugu.json --out $O $COMMON --fidelity $P --shard $k/4 ) > /tmp/lc17_${O}_$k.log 2>&1 || echo "FAIL $O $k" &
  done
  wait
  for k in 0 1 2 3; do [ "$(grep -c '^DONE' /tmp/lc17_${O}_$k.log)" -ge 3 ] || { echo "SHARD FAILED $O $k"; tail -3 /tmp/lc17_${O}_$k.log; exit 1; }; done
  echo "DONE $O $(date -u +%TZ)"
}
for P in final_j0 final_j2 none_j0; do job conf17 r17conf_comps_$P $PR/$P.json; done
echo LOCAL_COMPS17_DONE
