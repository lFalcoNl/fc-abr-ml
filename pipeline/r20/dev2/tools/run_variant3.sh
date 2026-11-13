#!/bin/bash
# (run_variant3.sh = run_variant2.sh with tools3/run_ml_g.py: same rows, plus G1 counters in OUTDIR/g1stats/ for R20g configs)
# Run one arm of the trace simulator (sim15, R19 binding evaluator "none_j0") on a set of R19 windows, in N parallel processes.
#
#   ./run_variant.sh CONFIG IDS OUTDIR [NPROC=4]
#
# CONFIG  an fcabr configuration or variant name (r19n, r20_stall80, the R15 config, ...)            -> OUTDIR/<CONFIG>.jsonl
#         or a comparator job: bola | thr_rmpc | fugu | comps (= all three jobs) | pensieve (R20 arm, -> OUTDIR/pensieve.jsonl)                      -> OUTDIR/dashjs_bola.jsonl, dashjs_throughput.jsonl,
#                                                                                                        released_robustmpc.jsonl, released_fugu.jsonl
# IDS     window ids of the R19 draw: "0-99", "3,7,12", "A" (even ids = tuning half), "B" (odd ids = check half), "A:slow", "B:normal", "all",
#         or @FILE (ids separated by whitespace/commas).  Optional env HEAD=M keeps the first M ids.
# OUTDIR  output directory (created).  Rows are sorted by window id; one JSON per window, same format as the committed R19 rows.
# NPROC   parallel processes (each single-threaded).
#
# FRESH=1 ./run_variant.sh ...  discards the chunk rows of an earlier identical command first.
# Re-running the same command resumes (rows already written are kept; fcabr run manifests refuse mixing different runs).
# Chunk work files: $SIMRUN/runs/_chunks/<tag>/ (ML) and $W3/cand15/runs/m/r20c_<tag>_c<j>/ (comparators); logs: $SIMRUN/logs/<tag>.c<j>.log
set -euo pipefail
. /home/user/r20_work/cand20/env.sh
CONFIG=$1; IDS=$2; OUT=$3; NP=${4:-4}
mkdir -p "$OUT" "$SIMRUN/logs"; OUT=$(cd "$OUT" && pwd)
H=$(printf '%s|%s|%s|%s' "$CONFIG" "$IDS" "${HEAD:-}" "$NP" | sha1sum | cut -c1-10)
TAG="rv_${H}"
if [ -n "${FRESH:-}" ]; then rm -rf "$SIMRUN/runs/_chunks/$TAG" $W3/cand15/runs/m/r20c_${TAG}_c*; fi   # FRESH=1: discard earlier chunk rows of this exact command
LISTS=$($PY -I $SIMRUN/tools/mklist.py "$TAG" "$IDS" --chunks "$NP" ${HEAD:+--head $HEAD})
T0=$(date +%s.%N)
export G1_STATS_DIR="$OUT/g1stats"; mkdir -p "$G1_STATS_DIR"
run_ml() {   # $1 = config
  local pids=() j=0
  for L in $LISTS; do
    ( cd $W3 && nice $PY -I $SIMRUN/tools3/run_ml_g.py screen --w3 $TREE --list $L --config "$1" --shard 0/1 --out $SIMRUN/runs/_chunks/$TAG/c$j \
        > $SIMRUN/logs/$TAG.$1.c$j.log 2>&1 ) & pids+=($!); j=$((j+1))
  done
  for p in "${pids[@]}"; do wait $p || { echo "FAILED: see $SIMRUN/logs/$TAG.$1.c*.log" >&2; exit 1; }; done
  $PY -I $SIMRUN/tools/merge_rows.py "$OUT/$1.jsonl" $SIMRUN/runs/_chunks/$TAG/c*/"$1".s0of1.jsonl
}
run_comp() { # $1 = job (bola|thr_rmpc|fugu), $2.. = row keys
  local job=$1; shift; local pids=() j=0
  for L in $LISTS; do
    ( cd $W3/cand15 && nice $PY -I $SIMRUN/tools/run_comp.py $job --list lists/$L.json --out r20c_${TAG}_c$j --shard 0/1 \
        > $SIMRUN/logs/$TAG.$job.c$j.log 2>&1 ) & pids+=($!); j=$((j+1))
  done
  for p in "${pids[@]}"; do wait $p || { echo "FAILED: see $SIMRUN/logs/$TAG.$job.c*.log" >&2; exit 1; }; done
  for k in "$@"; do $PY -I $SIMRUN/tools/merge_rows.py "$OUT/$k.jsonl" $W3/cand15/runs/m/r20c_${TAG}_c*/$k.s0of1.jsonl; done
}
case "$CONFIG" in
  bola)     run_comp bola dashjs_bola ;;
  thr_rmpc) run_comp thr_rmpc dashjs_throughput released_robustmpc ;;
  fugu)     run_comp fugu released_fugu ;;
  pensieve) run_comp pensieve pensieve ;;                       # R20 Pensieve comparator arm (pipeline/r14/pensieve20), not in 'comps'
  comps)    run_comp bola dashjs_bola; run_comp thr_rmpc dashjs_throughput released_robustmpc; run_comp fugu released_fugu ;;
  *)        run_ml "$CONFIG" ;;
esac
T1=$(date +%s.%N)
CPU=$(cat $SIMRUN/logs/$TAG.*.c*.log | awk '/^CPU_S/{s+=$2} END{printf "%.1f", s}')
echo "RUN_DONE $CONFIG cpu_s=$CPU ids=$IDS nproc=$NP wall_s=$(echo "$T1 - $T0" | bc) tag=$TAG out=$OUT"
