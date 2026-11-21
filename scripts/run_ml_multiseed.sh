#!/usr/bin/env bash
set -uo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming; cd "$ROOT"
PROFILES="${1:-stable_wifi_easy,office_wifi_easy,fake_recovery_mobile,home_evening_mild_congestion,lte_5g_handover,stadium_congestion_collapse,train_tunnel_fades,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts}"
SEEDS="${2:-8,29,47,61}"
BANK="${3:-backend/final_results_v9_multiseed}"
echo "[ml-ms] ML-only, profiles=$PROFILES seeds=$SEEDS model=$(shasum -a 256 frontend/public/models/v1/advanced_lstm.onnx|cut -c1-12)"
find backend/final_results -maxdepth 1 -name '*.json' -delete 2>/dev/null || true
SKIP_BUILD=1 SKIP_TRACE_GEN=1 ARCHIVE_FINAL_RESULTS=0 \
ALGORITHMS="advanced_full" NETWORK_PROFILES="$PROFILES" TRACE_SEEDS="$SEEDS" \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh
echo "[ml-ms] ML files produced: $(ls backend/final_results/*advanced_full* 2>/dev/null|wc -l|tr -d ' ')"
cp -p backend/final_results/*advanced_full* "$BANK"/ 2>/dev/null
echo "[ml-ms] merged into $BANK ($(ls $BANK/*.json|wc -l|tr -d ' ') files)"
