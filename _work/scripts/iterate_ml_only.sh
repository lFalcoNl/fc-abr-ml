#!/usr/bin/env bash
# 4x-faster ML iteration: runs ONLY advanced_full (classics come from cache).
# Usage: bash iterate_ml_only.sh "<trace1 trace2 ...>" <rounds> <out_subdir>
TRACES="${1:?traces}"; ROUNDS="${2:-3}"; OUT="backend/${3:-ml_only_iter}"
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming; mkdir -p "$OUT"
for tr in $TRACES; do
  have=$(ls "$OUT"/*_${tr}_seed42.json 2>/dev/null|wc -l|tr -d ' ')
  [ "$have" -ge "$ROUNDS" ] && { echo "[mlonly] skip $tr"; continue; }
  echo "[mlonly] run $tr x$ROUNDS $(date '+%H:%M:%S')"
  find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null
  SKIP_BUILD=1 SKIP_TRACE_GEN=1 ARCHIVE_FINAL_RESULTS=0 ALGORITHMS="advanced_full" \
    NETWORK_PROFILES="$tr" TRACE_SEEDS="42" MAX_ROUNDS="$ROUNDS" EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
    ./scripts/run_research_from_zero.sh >> _work/logs/ml_only.log 2>&1
  cp backend/final_results/*advanced_full*.json "$OUT"/ 2>/dev/null
  echo "[mlonly] done $tr $(date '+%H:%M:%S')"
done
echo "[mlonly] COMPLETE $(date '+%H:%M:%S')"
