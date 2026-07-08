#!/bin/bash
# Waits for the background training to finish deploying, then verifies the
# freshly trained model on the held-out validation set and prints a verdict
# plus the next command (the browser benchmark).
#
# Usage:  ./verify_after_training.sh [path-to-train-log]
cd "$(dirname "$0")"
LOG="${1:-/tmp/train2.log}"
PY=.venv-ml/bin/python3

echo "Waiting for training to finish (watching $LOG)..."
while true; do
    if grep -q "Deployed fresh model artifacts" "$LOG" 2>/dev/null; then
        echo "Training finished and model deployed."
        break
    fi
    if ! pgrep -f "train_models.py" >/dev/null; then
        if grep -q "Deployed fresh model artifacts" "$LOG" 2>/dev/null; then break; fi
        echo "Training process ended without deploy marker — check $LOG:"
        tail -20 "$LOG"; exit 1
    fi
    done=$(grep -c "^Epoch" "$LOG" 2>/dev/null || echo 0)
    printf "\r  epochs done: %s" "$done"; sleep 15
done

echo ""
echo "=== Verifying trained model on held-out validation set ==="
$PY ml/tests/test_model_inference.py
rc=$?

echo ""
echo "=== Stall-risk accuracy from training log (last epoch) ==="
grep -E "stall_risk|StallRisk" "$LOG" | tail -3 || echo "(metric not in epoch line; see evaluate())"

echo ""
if [ $rc -eq 0 ]; then
    echo "MODEL VERIFIED USABLE. Next: run the full browser benchmark:"
else
    echo "MODEL HAS GATE FAILURES (see above). Consider higher STALL_RISK_POS_WEIGHT or RETROSPECTIVE_BLEND before benchmarking. Benchmark command anyway:"
fi
cat <<'CMD'
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,bola,advanced_full \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=7,42,123,999 MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh 2>&1 | tee /tmp/full.log

# Then generate final_results report + tables:
node scripts/analyze_final_results.js --recompute-qoe backend/final_results | tee backend/final_results/SUMMARY_REPORT.txt
CMD
